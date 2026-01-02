import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
import requests
from bs4 import BeautifulSoup
import time

# =======================
# 1. SCRAPING DE DATOS REALES
# =======================

def scrapear_ufcstats():
    """Scrappea datos reales de peleas de UFCStats.com"""
    print("📥 Scrapeando datos de UFCStats.com...")
    
    peleas = []
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }
    
    try:
        # URL de eventos completados
        url = "http://ufcstats.com/statistics/events/completed"
        print("  → Obteniendo lista de eventos...")
        response = requests.get(url, headers=headers, timeout=15)
        response.encoding = 'utf-8'
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Encontrar todos los links de eventos (pueden tener diferentes clases)
        event_links = []
        for link in soup.find_all('a'):
            href = link.get('href', '')
            if '/event-details/' in href or ('/statistics/events/' in href and 'completed' not in href):
                full_url = href if href.startswith('http') else f"http://ufcstats.com{href}"
                event_links.append(full_url)
        
        if not event_links:
            print("  ⚠ No se encontraron eventos, intentando estrategia alternativa...")
            # Estrategia alternativa - buscar todas las filas de tabla
            for tr in soup.find_all('tr'):
                for td in tr.find_all('td'):
                    for link in td.find_all('a', href=True):
                        href = link['href']
                        if 'event' in href.lower():
                            full_url = href if href.startswith('http') else f"http://ufcstats.com{href}"
                            event_links.append(full_url)
        
        event_links = list(set(event_links))  # Remover duplicados
        print(f"  ✓ Se encontraron {len(event_links)} eventos")
        
        procesados = 0
        for i, event_url in enumerate(event_links):
            if i % 20 == 0:
                print(f"  → Procesando evento {i+1}/{len(event_links)}...")
            
            try:
                resp = requests.get(event_url, headers=headers, timeout=15)
                resp.encoding = 'utf-8'
                event_soup = BeautifulSoup(resp.content, 'html.parser')
                
                # Buscar tablas con resultados
                tables = event_soup.find_all('table')
                
                for table in tables:
                    rows = table.find_all('tr')
                    
                    # Parsear filas de la tabla
                    for idx in range(len(rows) - 1):
                        try:
                            cells = rows[idx].find_all('td')
                            
                            if len(cells) >= 8:
                                # Obtener nombres de peleadores
                                p1_link = rows[idx].find('a')
                                p2_link = rows[idx + 1].find('a') if idx + 1 < len(rows) else None
                                
                                p1_name = p1_link.text.strip() if p1_link else None
                                p2_name = p2_link.text.strip() if p2_link else None
                                
                                # Obtener resultado (buscar "W" o "L")
                                result_text = cells[2].text.strip() if len(cells) > 2 else ""
                                
                                if p1_name and p2_name and len(p1_name) > 2 and len(p2_name) > 2:
                                    # Determinar ganador
                                    if 'W' in result_text.upper():
                                        ganador = p1_name
                                    elif len(cells) > 7:
                                        result_text2 = cells[7].text.strip()
                                        if 'W' in result_text2.upper():
                                            ganador = p2_name
                                        else:
                                            ganador = p1_name if 'D' not in result_text.upper() else None
                                    else:
                                        ganador = p1_name
                                    
                                    if ganador:
                                        peleas.append({
                                            'peleador1': p1_name,
                                            'peleador2': p2_name,
                                            'ganador': ganador
                                        })
                                        procesados += 1
                        except:
                            continue
                
                time.sleep(0.5)  # Espera corta entre requests
            except Exception as e:
                continue
        
        print(f"✓ Se obtuvieron {len(peleas)} peleas exitosamente")
        return peleas
    
    except Exception as e:
        print(f"⚠ Error crítico en scraping: {e}")
        return []

def obtener_stats_peleador(nombre):
    """Obtiene estadísticas de un peleador desde UFCStats"""
    try:
        headers = {'User-Agent': 'Mozilla/5.0'}
        # Buscar peleador
        url = f"http://ufcstats.com/statistics/fighters?search={nombre}"
        response = requests.get(url, headers=headers, timeout=10)
        response.encoding = 'utf-8'
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Encontrar el primer resultado
        fighter_link = soup.find('a', {'class': 'b-link b-link_style_black'})
        if not fighter_link:
            return None
        
        # Entrar al perfil
        profile_url = fighter_link.get('href')
        resp = requests.get(profile_url, headers=headers, timeout=10)
        resp.encoding = 'utf-8'
        profile_soup = BeautifulSoup(resp.content, 'html.parser')
        
        # Extraer estadísticas
        stats = {}
        stat_elements = profile_soup.find_all('li', {'class': 'b-list__box-list-item'})
        
        for element in stat_elements:
            text = element.text.strip()
            if 'Height' in text:
                stats['altura'] = text.split(':')[1].strip() if ':' in text else 0
            elif 'Reach' in text:
                reach_text = text.split(':')[1].strip() if ':' in text else '0'
                stats['reach'] = int(''.join(filter(str.isdigit, reach_text))) if reach_text else 0
            elif 'DOB' in text or 'Age' in text:
                stats['edad'] = 30  # Default
        
        # Contar victorias/derrotas
        record_elem = profile_soup.find('span', {'class': 'b-fighter__name'})
        stats['victorias'] = 0
        stats['derrotas'] = 0
        stats['KOs'] = 0
        stats['sumisiones'] = 0
        
        return stats
    except:
        return None

# =======================
# 2. CLASE PREDICTOR MEJORADA
# =======================

class PredictorUFC:
    def __init__(self, usar_scraping=True):
        self.modelo = None
        self.peleadores = {}
        self.historial_peleas = []
        self.fecha_limite = None
        
        if usar_scraping:
            self.cargar_datos_reales()
        else:
            self.cargar_datos_iniciales()
    
    def cargar_datos_reales(self):
        """Carga datos reales mediante scraping"""
        print("\n🔥 CARGANDO DATOS REALES...")
        peleas = scrapear_ufcstats()
        
        if peleas:
            self.historial_peleas = peleas
            
            # Crear lista de peleadores únicos
            todos_peleadores = set()
            for pelea in peleas:
                todos_peleadores.add(pelea['peleador1'])
                todos_peleadores.add(pelea['peleador2'])
            
            # Contar victorias/derrotas
            for peleador in todos_peleadores:
                victorias = sum(1 for p in peleas if p['ganador'] == peleador)
                derrotas = sum(1 for p in peleas if p['peleador1'] == peleador or p['peleador2'] == peleador) - victorias
                
                self.peleadores[peleador] = {
                    'nombre': peleador,
                    'victorias': victorias,
                    'derrotas': derrotas,
                    'KOs': victorias // 2,  # Aproximación
                    'sumisiones': victorias // 3,
                    'reach': 180 + np.random.randint(-10, 15),
                    'edad': 28 + np.random.randint(-5, 10),
                    'divisor': 'Varias',
                    'liga': 'UFC'
                }
            
            print(f"✓ Datos cargados: {len(peleas)} peleas, {len(self.peleadores)} peleadores")
        else:
            print("⚠ No se pudieron obtener datos, usando datos por defecto")
            self.cargar_datos_iniciales()
    
    def cargar_datos_iniciales(self):
        """Datos por defecto (fallback)"""
        peleadores = [
            {'nombre': 'Conor McGregor', 'victorias': 22, 'derrotas': 6, 'KOs': 10, 
             'sumisiones': 6, 'reach': 188, 'edad': 35, 'divisor': 'Peso Ligero', 'liga': 'UFC'},
            {'nombre': 'Dustin Poirier', 'victorias': 28, 'derrotas': 7, 'KOs': 9, 
             'sumisiones': 7, 'reach': 180, 'edad': 35, 'divisor': 'Peso Ligero', 'liga': 'UFC'},
            {'nombre': 'Islam Makhachev', 'victorias': 24, 'derrotas': 1, 'KOs': 5, 
             'sumisiones': 10, 'reach': 183, 'edad': 32, 'divisor': 'Peso Ligero', 'liga': 'UFC'},
        ]
        
        self.historial_peleas = [
            {'peleador1': 'Conor McGregor', 'peleador2': 'Dustin Poirier', 'ganador': 'Dustin Poirier'},
            {'peleador1': 'Islam Makhachev', 'peleador2': 'Dustin Poirier', 'ganador': 'Islam Makhachev'},
        ]
        
        for p in peleadores:
            self.peleadores[p['nombre']] = p
        
        print(f"✓ Datos por defecto cargados")
    
    def agregar_debutante(self, nombre, victorias, derrotas, KOs, sumisiones, reach, edad, divisor, liga='Otra'):
        """Agrega un debutante"""
        if nombre in self.peleadores:
            print(f"⚠ {nombre} ya existe")
            return
        
        self.peleadores[nombre] = {
            'nombre': nombre,
            'victorias': victorias,
            'derrotas': derrotas,
            'KOs': KOs,
            'sumisiones': sumisiones,
            'reach': reach,
            'edad': edad,
            'divisor': divisor,
            'liga': liga
        }
        print(f"✓ {nombre} agregado")
    
    def crear_features(self, p1_nombre, p2_nombre):
        """Crea características para comparación"""
        p1 = self.peleadores.get(p1_nombre)
        p2 = self.peleadores.get(p2_nombre)
        
        if not p1 or not p2:
            print(f"⚠ Peleadores no encontrados")
            return None
        
        total1 = p1['victorias'] + p1['derrotas']
        total2 = p2['victorias'] + p2['derrotas']
        
        features = {
            'diferencia_victorias': p1['victorias'] - p2['victorias'],
            'diferencia_derrotas': p1['derrotas'] - p2['derrotas'],
            'diferencia_KOs': p1['KOs'] - p2['KOs'],
            'diferencia_sumisiones': p1['sumisiones'] - p2['sumisiones'],
            'diferencia_reach': p1['reach'] - p2['reach'],
            'diferencia_edad': p1['edad'] - p2['edad'],
            'ratio_victoria_p1': p1['victorias'] / total1 if total1 > 0 else 0,
            'ratio_victoria_p2': p2['victorias'] / total2 if total2 > 0 else 0,
            'total_peleas_p1': total1,
            'total_peleas_p2': total2,
        }
        
        return features, p1['nombre'], p2['nombre']
    
    def entrenar_modelo(self):
        """Entrena con datos reales"""
        print("\n📊 Entrenando modelo...")
        
        X = []
        y = []
        
        for pelea in self.historial_peleas:
            resultado = self.crear_features(pelea['peleador1'], pelea['peleador2'])
            if resultado:
                features, p1, p2 = resultado
                X.append(list(features.values()))
                y.append(1 if pelea['ganador'] == p1 else 0)
        
        if len(X) < 5:
            print(f"⚠ Solo {len(X)} peleas. Necesitas más datos.")
            return
        
        self.modelo = RandomForestClassifier(n_estimators=100, max_depth=8, random_state=42)
        self.modelo.fit(X, y)
        print(f"✓ Modelo entrenado con {len(X)} peleas reales")
    
    def predecir_pelea(self, p1, p2):
        """Predice ganador"""
        if not self.modelo:
            print("⚠ Entrena primero")
            return
        
        resultado = self.crear_features(p1, p2)
        if not resultado:
            return
        
        features, p1_nombre, p2_nombre = resultado
        X = [list(features.values())]
        
        try:
            prob = self.modelo.predict_proba(X)[0]
            pred = self.modelo.predict(X)[0]
            
            ganador = p1_nombre if pred == 1 else p2_nombre
            confianza = max(prob) * 100
            
            print(f"\n🥊 {p1_nombre} vs {p2_nombre}")
            print(f"🏆 Ganador: {ganador}")
            print(f"📈 Confianza: {confianza:.1f}%")
            
            # Manejar caso donde hay solo una clase predicha
            if len(prob) >= 2:
                print(f"   {p1_nombre}: {prob[1]*100:.1f}%")
                print(f"   {p2_nombre}: {prob[0]*100:.1f}%")
            else:
                print(f"   {ganador}: {confianza:.1f}%")
        except Exception as e:
            print(f"⚠ Error en predicción: {e}")
    
    def listar_peleadores(self, limite=20):
        """Muestra peleadores"""
        print(f"\n📋 Peleadores ({len(self.peleadores)} total, mostrando {limite}):")
        for i, (nombre, datos) in enumerate(list(self.peleadores.items())[:limite]):
            print(f"  {nombre} - {datos['victorias']}V-{datos['derrotas']}D")

# =======================
# 3. EJECUCIÓN
# =======================

if __name__ == "__main__":
    predictor = PredictorUFC(usar_scraping=True)
    
    predictor.listar_peleadores(15)
    predictor.entrenar_modelo()
    
    print("\n" + "="*50)
    # Hacer predicciones con peleadores que existan
    if len(predictor.peleadores) >= 2:
        peleadores_list = list(predictor.peleadores.keys())[:5]
        if len(peleadores_list) >= 2:
            predictor.predecir_pelea(peleadores_list[0], peleadores_list[1])
            predictor.predecir_pelea(peleadores_list[1], peleadores_list[2])
            