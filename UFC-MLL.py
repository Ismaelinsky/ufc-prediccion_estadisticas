import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from collections import defaultdict
import pickle
import os
import os
os.chdir('UFC')  # Cambiar a la carpeta UFC si está corriendo desde arriba

class PredictorMLUFC:
    def __init__(self):
        self.modelo = None
        self.scaler = StandardScaler()
        self.stats_peleador = defaultdict(lambda: {
            'victorias': 0,
            'derrotas': 0,
            'KOs': 0,
            'sumisiones': 0,
            'decisiones': 0,
            'golpes_sig_x_pelea': 0,
            'golpes_totales_x_pelea': 0,
            'takedowns_x_pelea': 0,
            'takedown_def_%': 0,
            'sub_intentos_x_pelea': 0,
            'reach': 0,
            'stance': 'Unknown',
            'peleas_totales': 0,
            'ko_rate': 0,
            'sub_rate': 0,
            'decision_rate': 0
        })
        
        self.nombres_features = [
            'elo_diff', 'victorias_diff', 'derrotas_diff', 'peleas_totales_diff',
            'ko_rate_diff', 'sub_rate_diff', 'decision_rate_diff',
            'golpes_sig_diff', 'golpes_tot_diff', 'takedown_diff', 'td_def_diff',
            'sub_intent_diff', 'reach_diff', 'experiencia_diff'
        ]
        
        self.cargar_todos_datos()
        self.entrenar_modelo()
    
    def cargar_todos_datos(self):
        """Carga y procesa TODOS los datos disponibles"""
        print("📁 Cargando todos los datos...")
        
        # 1. Cargar características de peleadores
        print("  → Cargando características físicas...")
        df_fighter = pd.read_csv('ufc_fighter_tott.csv')
        for _, row in df_fighter.iterrows():
            name = str(row['FIGHTER']).strip()
            reach = row['REACH']
            stance = row['STANCE']
            
            if reach != '--':
                try:
                    reach_num = int(reach.replace('"', '').split("'")[0]) * 12 if "'" in str(reach) else int(str(reach).split()[0])
                    self.stats_peleador[name]['reach'] = reach_num
                except:
                    pass
            
            if stance and str(stance) != 'nan':
                self.stats_peleador[name]['stance'] = stance
        
        # 2. Cargar estadísticas detalladas por pelea
        print("  → Cargando estadísticas de peleas...")
        df_stats = pd.read_csv('ufc_fight_stats.csv')
        
        # Agrupar estadísticas por peleador
        stats_por_pelea = defaultdict(list)
        
        for _, row in df_stats.iterrows():
            try:
                fighter = str(row['FIGHTER']).strip()
                
                # Extraer números de las estadísticas
                golpes_sig = self._extraer_numero(row['SIG.STR.'])
                golpes_tot = self._extraer_numero(row['TOTAL STR.'])
                takedowns = self._extraer_numero(row['TD'])
                td_pct = self._extraer_numero(row['TD %'])
                sub_att = self._extraer_numero(row['SUB.ATT'])
                
                stats_por_pelea[fighter].append({
                    'golpes_sig': golpes_sig,
                    'golpes_tot': golpes_tot,
                    'takedowns': takedowns,
                    'td_pct': td_pct,
                    'sub_att': sub_att
                })
            except:
                continue
        
        # Calcular promedios por peleador
        for fighter, peleas in stats_por_pelea.items():
            if peleas:
                self.stats_peleador[fighter]['golpes_sig_x_pelea'] = np.mean([p['golpes_sig'] for p in peleas])
                self.stats_peleador[fighter]['golpes_totales_x_pelea'] = np.mean([p['golpes_tot'] for p in peleas])
                self.stats_peleador[fighter]['takedowns_x_pelea'] = np.mean([p['takedowns'] for p in peleas])
                self.stats_peleador[fighter]['takedown_def_%'] = np.mean([p['td_pct'] for p in peleas])
                self.stats_peleador[fighter]['sub_intentos_x_pelea'] = np.mean([p['sub_att'] for p in peleas])
        
        # 3. Cargar resultados de peleas y calcular registros
        print("  → Cargando resultados de peleas...")
        df_results = pd.read_csv('ufc_fight_results.csv')
        
        for _, row in df_results.iterrows():
            try:
                bout = str(row['BOUT']).strip()
                outcome = str(row['OUTCOME']).strip()
                method = str(row['METHOD']).strip()
                
                # Separar peleadores
                if ' vs. ' in bout:
                    f1, f2 = bout.split(' vs. ', 1)
                else:
                    continue
                
                f1 = f1.strip()
                f2 = f2.strip()
                
                # Actualizar records
                self.stats_peleador[f1]['peleas_totales'] += 1
                self.stats_peleador[f2]['peleas_totales'] += 1
                
                # Determinar ganador y actualizar
                if outcome == 'W/L':
                    self.stats_peleador[f1]['victorias'] += 1
                    self.stats_peleador[f2]['derrotas'] += 1
                    ganador = f1
                elif outcome == 'L/W':
                    self.stats_peleador[f2]['victorias'] += 1
                    self.stats_peleador[f1]['derrotas'] += 1
                    ganador = f2
                else:
                    continue
                
                # Actualizar método de victoria
                if 'KO' in method.upper() or 'TKO' in method.upper():
                    self.stats_peleador[ganador]['KOs'] += 1
                elif 'SUB' in method.upper():
                    self.stats_peleador[ganador]['sumisiones'] += 1
                else:
                    self.stats_peleador[ganador]['decisiones'] += 1
                
            except:
                continue
        
        # Calcular tasas
        for fighter in self.stats_peleador:
            vic = self.stats_peleador[fighter]['victorias']
            total = self.stats_peleador[fighter]['peleas_totales']
            
            if total > 0:
                self.stats_peleador[fighter]['ko_rate'] = self.stats_peleador[fighter]['KOs'] / vic if vic > 0 else 0
                self.stats_peleador[fighter]['sub_rate'] = self.stats_peleador[fighter]['sumisiones'] / vic if vic > 0 else 0
                self.stats_peleador[fighter]['decision_rate'] = self.stats_peleador[fighter]['decisiones'] / vic if vic > 0 else 0
        
        print(f"✓ {len(self.stats_peleador)} peleadores cargados")
    
    def _extraer_numero(self, valor):
        """Extrae número de strings como '145 of 200'"""
        try:
            if pd.isna(valor) or valor == '--':
                return 0
            str_val = str(valor).strip()
            if ' of ' in str_val:
                return int(str_val.split(' of ')[0])
            return int(str_val)
        except:
            return 0
    
    def crear_features(self, f1, f2):
        """Crea features para predecir entre dos peleadores"""
        s1 = self.stats_peleador[f1]
        s2 = self.stats_peleador[f2]
        
        # Si alguno no tiene datos, retorna None
        if s1['peleas_totales'] == 0 or s2['peleas_totales'] == 0:
            return None
        
        features = [
            s1['victorias'] / s1['peleas_totales'] - s2['victorias'] / s2['peleas_totales'],  # elo_diff
            s1['victorias'] - s2['victorias'],  # victorias_diff
            s1['derrotas'] - s2['derrotas'],  # derrotas_diff
            s1['peleas_totales'] - s2['peleas_totales'],  # peleas_totales_diff
            s1['ko_rate'] - s2['ko_rate'],  # ko_rate_diff
            s1['sub_rate'] - s2['sub_rate'],  # sub_rate_diff
            s1['decision_rate'] - s2['decision_rate'],  # decision_rate_diff
            s1['golpes_sig_x_pelea'] - s2['golpes_sig_x_pelea'],  # golpes_sig_diff
            s1['golpes_totales_x_pelea'] - s2['golpes_totales_x_pelea'],  # golpes_tot_diff
            s1['takedowns_x_pelea'] - s2['takedowns_x_pelea'],  # takedown_diff
            s1['takedown_def_%'] - s2['takedown_def_%'],  # td_def_diff
            s1['sub_intentos_x_pelea'] - s2['sub_intentos_x_pelea'],  # sub_intent_diff
            s1['reach'] - s2['reach'],  # reach_diff
            (s1['victorias'] + s1['derrotas']) - (s2['victorias'] + s2['derrotas'])  # experiencia_diff
        ]
        
        return features
    
    def entrenar_modelo(self):
        """Entrena el modelo con todos los datos disponibles"""
        print("\n📊 Creando dataset de entrenamiento...")
        
        X = []
        y = []
        
        # Crear combinaciones de peleadores
        peleadores = list(self.stats_peleador.keys())
        
        # Para cada pelea, usar el resultado como label
        df_results = pd.read_csv('ufc_fight_results.csv')
        
        for _, row in df_results.iterrows():
            try:
                bout = str(row['BOUT']).strip()
                outcome = str(row['OUTCOME']).strip()
                
                if ' vs. ' not in bout:
                    continue
                
                f1, f2 = bout.split(' vs. ', 1)
                f1 = f1.strip()
                f2 = f2.strip()
                
                # Determinar ganador ANTES de crear features
                if outcome == 'W/L':
                    label = 1
                elif outcome == 'L/W':
                    label = 0
                else:
                    continue
                
                # Ahora crear features
                features = self.crear_features(f1, f2)
                if features is None:
                    continue
                
                # Si llegamos aquí, tenemos features y label válidos
                X.append(features)
                y.append(label)
                
            except:
                continue
        
        if len(X) < 100:
            print(f"⚠ Datos insuficientes: {len(X)} muestras")
            return
        
        print(f"✓ Dataset creado con {len(X)} peleas")
        
        X = np.array(X)
        y = np.array(y)
        
        # Entrenar modelo
        print("\n🧠 Entrenando modelo RandomForest...")
        
        self.scaler.fit(X)
        X_scaled = self.scaler.transform(X)
        
        self.modelo = RandomForestClassifier(
            n_estimators=200,
            max_depth=15,
            min_samples_split=5,
            random_state=42,
            n_jobs=-1
        )
        
        self.modelo.fit(X_scaled, y)
        
        # Calcular precisión
        precision = self.modelo.score(X_scaled, y)
        print(f"✓ Modelo entrenado - Precisión: {precision*100:.2f}%")
        
        # Guardar modelo
        with open('modelo_ufc.pkl', 'wb') as f:
            pickle.dump({'modelo': self.modelo, 'scaler': self.scaler}, f)
        print("✓ Modelo guardado en modelo_ufc.pkl")
    
    def predecir_pelea(self, f1, f2):
        """Predice ganador entre dos peleadores"""
        
        if not self.modelo:
            print("⚠ Modelo no entrenado")
            return
        
        s1 = self.stats_peleador[f1]
        s2 = self.stats_peleador[f2]
        
        if s1['peleas_totales'] == 0 or s2['peleas_totales'] == 0:
            print(f"⚠ Datos insuficientes para uno de los peleadores")
            return
        
        features = self.crear_features(f1, f2)
        if features is None:
            print("⚠ No se puede crear predicción")
            return
        
        X = np.array([features])
        X_scaled = self.scaler.transform(X)
        
        prob = self.modelo.predict_proba(X_scaled)[0]
        pred = self.modelo.predict(X_scaled)[0]
        
        ganador = f1 if pred == 1 else f2
        confianza = max(prob) * 100
        
        # Mostrar predicción
        print(f"\n{'='*70}")
        print(f"🥊 PREDICCIÓN: {f1} vs {f2}")
        print(f"{'='*70}")
        
        print(f"\n📊 ESTADÍSTICAS:")
        print(f"   {f1}: {s1['victorias']}V-{s1['derrotas']}D | Peleas: {s1['peleas_totales']} | KO Rate: {s1['ko_rate']:.1%}")
        print(f"   {f2}: {s2['victorias']}V-{s2['derrotas']}D | Peleas: {s2['peleas_totales']} | KO Rate: {s2['ko_rate']:.1%}")
        
        print(f"\n📈 OFENSIVA (Golpes por pelea):")
        print(f"   {f1}: {s1['golpes_sig_x_pelea']:.1f} sig. | {s1['golpes_totales_x_pelea']:.1f} totales")
        print(f"   {f2}: {s2['golpes_sig_x_pelea']:.1f} sig. | {s2['golpes_totales_x_pelea']:.1f} totales")
        
        print(f"\n🤼 LUCHA:")
        print(f"   {f1}: {s1['takedowns_x_pelea']:.1f} TDs/pelea | Defensa: {s1['takedown_def_%']:.1f}%")
        print(f"   {f2}: {s2['takedowns_x_pelea']:.1f} TDs/pelea | Defensa: {s2['takedown_def_%']:.1f}%")
        
        print(f"\n🏆 PREDICCIÓN FINAL:")
        print(f"   Ganador: {ganador}")
        print(f"   Confianza: {confianza:.1f}%")
        print(f"   {f1}: {prob[1]*100:.1f}%")
        print(f"   {f2}: {prob[0]*100:.1f}%")
        print(f"{'='*70}\n")
    
    def listar_top_peleadores(self, top=20):
        """Muestra mejores peleadores"""
        print(f"\n🏅 TOP {top} PELEADORES (con 5+ peleas):")
        
        # Filtrar peleadores con 5+ peleas PRIMERO
        peleadores_filtrados = {name: stats for name, stats in self.stats_peleador.items() 
                                if stats['peleas_totales'] >= 5}
        
        # LUEGO ranking
        peleadores_ranked = sorted(
            peleadores_filtrados.items(),
            key=lambda x: x[1]['victorias'] / x[1]['peleas_totales'],
            reverse=True
        )
        
        for i, (name, stats) in enumerate(peleadores_ranked[:top], 1):
            wr = stats['victorias'] / stats['peleas_totales']
            print(f"{i:2d}. {name:35s} | {stats['victorias']}V-{stats['derrotas']}D | {wr*100:5.1f}% WR | Golpes: {stats['golpes_sig_x_pelea']:.1f}")

# =======================
# EJECUCIÓN
# =======================
if __name__ == "__main__":
    predictor = PredictorMLUFC()
    
    predictor.listar_top_peleadores(15)
    
    # MEDIR EFICACIA
    predictor.medir_eficacia()
    predictor.backtest_predicciones(100)
    
    print("\n" + "="*70)
    print("🥊 PREDICTOR DE PELEAS UFC")
    print("="*70)
    
    while True:
        f1 = input("\nIngresa nombre peleador 1 (o 'salir'): ").strip()
        if f1.lower() == 'salir':
            break
        
        f2 = input("Ingresa nombre peleador 2: ").strip()
        
        predictor.predecir_pelea(f1, f2)