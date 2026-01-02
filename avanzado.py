def analisis_experto(self, f1, f2, prob_f1, prob_f2):
        """Sistema interactivo para análisis de experto"""
        
        print(f"\n{'='*70}")
        print(f"🎯 ANÁLISIS DE EXPERTO - Información cualitativa")
        print(f"{'='*70}")
        
        ajustes = {f1: 0, f2: 0}
        factores_detectados = {f1: [], f2: []}
        
        # Análisis para f1
        print(f"\n📋 {f1}:")
        print(f"   ¿Viste algo en video que cambie tu análisis?")
        
        corte_peso_f1 = input(f"   ¿Sufrió mucho el corte de peso? (s/n): ").lower()
        if corte_peso_f1 == 's':
            ajustes[f1] -= 15
            factores_detectados[f1].append("Corte de peso severo")
        
        lesion_calentamiento_f1 = input(f"   ¿Se lesionó o algo en calentamiento? (s/n): ").lower()
        if lesion_calentamiento_f1 == 's':
            ajustes[f1] -= 20
            factores_detectados[f1].append("Lesión/problema en calentamiento")
        
        lesion_privada_f1 = input(f"   ¿Sospechás lesión privada no reportada? (s/n): ").lower()
        if lesion_privada_f1 == 's':
            ajustes[f1] -= 25
            factores_detectados[f1].append("Posible lesión privada")
        
        forma_fisica_f1 = input(f"   ¿Se ve fuera de forma? (s/n): ").lower()
        if forma_fisica_f1 == 's':
            ajustes[f1] -= 10
            factores_detectados[f1].append("Fuera de forma")
        
        mejora_f1 = input(f"   ¿Has notado mejora/cambios técnicos? (s/n): ").lower()
        if mejora_f1 == 's':
            ajustes[f1] += 15
            factores_detectados[f1].append("Mejora técnica/física")
        
        # Análisis para f2
        print(f"\n📋 {f2}:")
        print(f"   ¿Viste algo en video que cambie tu análisis?")
        
        corte_peso_f2 = input(f"   ¿Sufrió mucho el corte de peso? (s/n): ").lower()
        if corte_peso_f2 == 's':
            ajustes[f2] -= 15
            factores_detectados[f2].append("Corte de peso severo")
        
        lesion_calentamiento_f2 = input(f"   ¿Se lesionó o algo en calentamiento? (s/n): ").lower()
        if lesion_calentamiento_f2 == 's':
            ajustes[f2] -= 20
            factores_detectados[f2].append("Lesión/problema en calentamiento")
        
        lesion_privada_f2 = input(f"   ¿Sospechás lesión privada no reportada? (s/n): ").lower()
        if lesion_privada_f2 == 's':
            ajustes[f2] -= 25
            factores_detectados[f2].append("Posible lesión privada")
        
        forma_fisica_f2 = input(f"   ¿Se ve fuera de forma? (s/n): ").lower()
        if forma_fisica_f2 == 's':
            ajustes[f2] -= 10
            factores_detectados[f2].append("Fuera de forma")
        
        mejora_f2 = input(f"   ¿Has notado mejora/cambios técnicos? (s/n): ").lower()
        if mejora_f2 == 's':
            ajustes[f2] += 15
            factores_detectados[f2].append("Mejora técnica/física")
        
        # Calcular nueva predicción
        print(f"\n{'='*70}")
        print(f"📊 PREDICCIÓN AJUSTADA CON ANÁLISIS DE EXPERTO")
        print(f"{'='*70}")
        
        # Mostrar factores detectados
        if factores_detectados[f1] or factores_detectados[f2]:
            print(f"\n🔍 FACTORES DETECTADOS:")
            if factores_detectados[f1]:
                print(f"   {f1}:")
                for factor in factores_detectados[f1]:
                    print(f"      - {factor}")
            if factores_detectados[f2]:
                print(f"   {f2}:")
                for factor in factores_detectados[f2]:
                    print(f"      - {factor}")
        
        # Ajustar probabilidades
        prob_ajustada_f1 = prob_f1 + (ajustes[f1] / 100)
        prob_ajustada_f2 = prob_f2 + (ajustes[f2] / 100)
        
        # Normalizar a rango [0, 1]
        prob_ajustada_f1 = max(0, min(1, prob_ajustada_f1))
        prob_ajustada_f2 = max(0, min(1, prob_ajustada_f2))
        
        # Renormalizar para que sumen 1
        total = prob_ajustada_f1 + prob_ajustada_f2
        if total > 0:
            prob_ajustada_f1 /= total
            prob_ajustada_f2 /= total
        
        ganador = f1 if prob_ajustada_f1 > prob_ajustada_f2 else f2
        confianza = max(prob_ajustada_f1, prob_ajustada_f2) * 100
        
        print(f"\n🏆 PREDICCIÓN FINAL (Con análisis de experto):")
        print(f"   Ganador: {ganador}")
        print(f"   Confianza: {confianza:.1f}%")
        print(f"   {f1}: {prob_ajustada_f1*100:.1f}%")
        print(f"   {f2}: {prob_ajustada_f2*100:.1f}%")
        
        if abs(ajustes[f1]) > 0 or abs(ajustes[f2]) > 0:
            print(f"\n📈 AJUSTES APLICADOS:")
            if ajustes[f1] != 0:
                print(f"   {f1}: {ajustes[f1]:+d}%")
            if ajustes[f2] != 0:
                print(f"   {f2}: {ajustes[f2]:+d}%")
        
        print(f"{'='*70}\n")
        
        return ganador, confianza    
def analisis_experto(self, f1, f2):
        """Placeholder para análisis de experto"""
        pass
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
            'decision_rate': 0,
            'opponent_strength': 0,  # NEW: Promedio de fuerza de oponentes
            'oponentes': []  # NEW: Lista de oponentes enfrentados
        })
        
        # CONTEXTO: Peleadores retirados, debutantes, etc.
        self.contexto_peleador = {
            'Amanda Nunes': {'estado': 'retirado', 'nota': 'Retirada desde 2021'},
            'Ronda Rousey': {'estado': 'retirado', 'nota': 'Retirada del UFC'},
            'Georges St-Pierre': {'estado': 'retirado', 'nota': 'Retirado'},
            'GSP': {'estado': 'retirado', 'nota': 'Retirado (Georges St-Pierre)'},
            'Kayla Harrison': {'estado': 'activo_top', 'nota': 'Activa, exolímpica judo'},
        }
        
        self.nombres_features = [
            'elo_diff_ponderado', 'victorias_diff', 'derrotas_diff', 'peleas_totales_diff',
            'ko_rate_diff', 'sub_rate_diff', 'decision_rate_diff',
            'golpes_sig_diff', 'golpes_tot_diff', 'takedown_diff', 'td_def_diff',
            'sub_intent_diff', 'reach_diff', 'experiencia_diff', 'confiabilidad_datos'
        ]
        
        self.cargar_todos_datos()
        self.calcular_opponent_strength()  # NEW
        self.entrenar_modelo()
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from collections import defaultdict
import pickle
import os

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
            'elo_diff_ponderado', 'victorias_diff', 'derrotas_diff', 'peleas_totales_diff',
            'ko_rate_diff', 'sub_rate_diff', 'decision_rate_diff',
            'golpes_sig_diff', 'golpes_totales_x_pelea', 'takedown_diff', 'td_def_diff',
            'sub_intent_diff', 'reach_diff', 'experiencia_diff', 'confiabilidad_datos'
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
        
        # PONDERACIÓN DE EXPERIENCIA - Feature nuevo importante
        # Peleadores con más peleas tienen más datos confiables
        exp_weight_1 = min(s1['peleas_totales'] / 20, 1.0)  # Max 1.0 en 20 peleas
        exp_weight_2 = min(s2['peleas_totales'] / 20, 1.0)
        
        features = [
            (s1['victorias'] / s1['peleas_totales'] - s2['victorias'] / s2['peleas_totales']) * max(exp_weight_1, exp_weight_2),  # elo_diff ponderado
            s1['victorias'] - s2['victorias'],  # victorias_diff
            (s1['derrotas'] - s2['derrotas']) * -1,  # derrotas_diff (menos derrotas es mejor)
            s1['peleas_totales'] - s2['peleas_totales'],  # peleas_totales_diff - IMPORTANTE
            s1['ko_rate'] - s2['ko_rate'],  # ko_rate_diff
            s1['sub_rate'] - s2['sub_rate'],  # sub_rate_diff
            s1['decision_rate'] - s2['decision_rate'],  # decision_rate_diff
            s1['golpes_sig_x_pelea'] - s2['golpes_sig_x_pelea'],  # golpes_sig_diff
            s1['golpes_totales_x_pelea'] - s2['golpes_totales_x_pelea'],  # golpes_tot_diff
            s1['takedowns_x_pelea'] - s2['takedowns_x_pelea'],  # takedown_diff
            s1['takedown_def_%'] - s2['takedown_def_%'],  # td_def_diff
            s1['sub_intentos_x_pelea'] - s2['sub_intentos_x_pelea'],  # sub_intent_diff
            s1['reach'] - s2['reach'],  # reach_diff
            (s1['victorias'] + s1['derrotas']) - (s2['victorias'] + s2['derrotas']),  # experiencia_diff - CRÍTICO
            exp_weight_1 - exp_weight_2  # Confiabilidad de datos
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
        
        # Calcular confiabilidad de datos
        exp_weight_1 = min(s1['peleas_totales'] / 20, 1.0)
        exp_weight_2 = min(s2['peleas_totales'] / 20, 1.0)
        confiabilidad = min(exp_weight_1, exp_weight_2) * 100
        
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
        
        # NUEVA SECCIÓN: CALIDAD DE OPONENTES
        opp_diff = s1['opponent_strength'] - s2['opponent_strength']
        print(f"\n👥 CALIDAD DE OPONENTES ENFRENTADOS:")
        print(f"   {f1}: Rating {s1['opponent_strength']:.1f} | {len(s1['oponentes'])} oponentes")
        print(f"   {f2}: Rating {s2['opponent_strength']:.1f} | {len(s2['oponentes'])} oponentes")
        
        if abs(opp_diff) > 30:
            if opp_diff > 30:
                print(f"   ✓ {f1} enfrentó oponentes SIGNIFICATIVAMENTE más fuertes")
            else:
                print(f"   ✓ {f2} enfrentó oponentes SIGNIFICATIVAMENTE más fuertes")
        elif abs(opp_diff) > 0:
            if opp_diff > 0:
                print(f"   • {f1} tuvo rivales un poco más fuertes")
            else:
                print(f"   • {f2} tuvo rivales un poco más fuertes")
        
        # CONTEXTO
        contexto_f1 = self.contexto_peleador.get(f1)
        contexto_f2 = self.contexto_peleador.get(f2)
        
        if contexto_f1 or contexto_f2:
            print(f"\n⚠️  CONTEXTO IMPORTANTE:")
            if contexto_f1:
                print(f"   {f1}: {contexto_f1['nota']}")
            if contexto_f2:
                print(f"   {f2}: {contexto_f2['nota']}")
        
        print(f"\n🏆 PREDICCIÓN DEL MODELO:")
        print(f"   Ganador: {ganador}")
        print(f"   Confianza: {confianza:.1f}%")
        print(f"   Confiabilidad de datos: {confiabilidad:.1f}% ⚠️")
        print(f"   {f1}: {prob[1]*100:.1f}%")
        print(f"   {f2}: {prob[0]*100:.1f}%")
        
        # AJUSTE POR CONTEXTO
        ajuste_necesario = False
        prediccion_ajustada_f1 = prob[1]
        prediccion_ajustada_f2 = prob[0]
        
        # Si uno está retirado, penalizar mucho
        if contexto_f1 and contexto_f1['estado'] == 'retirado':
            ajuste_necesario = True
            prediccion_ajustada_f1 *= 0.3  # Reduce a 30%
            prediccion_ajustada_f2 *= 3.3  # Aumenta
        
        if contexto_f2 and contexto_f2['estado'] == 'retirado':
            ajuste_necesario = True
            prediccion_ajustada_f2 *= 0.3  # Reduce a 30%
            prediccion_ajustada_f1 *= 3.3  # Aumenta
        
        # Si uno es activo_top con pocas peleas pero es élite (judo, etc)
        if contexto_f1 and contexto_f1['estado'] == 'activo_top' and s1['peleas_totales'] < 5:
            ajuste_necesario = True
            prediccion_ajustada_f1 *= 1.3  # +30%
        
        if contexto_f2 and contexto_f2['estado'] == 'activo_top' and s2['peleas_totales'] < 5:
            ajuste_necesario = True
            prediccion_ajustada_f2 *= 1.3  # +30%
        
        # Normalizar
        total = prediccion_ajustada_f1 + prediccion_ajustada_f2
        prediccion_ajustada_f1 /= total
        prediccion_ajustada_f2 /= total
        
        # Mostrar predicción ajustada si es necesario
        if ajuste_necesario:
            ganador_ajustado = f1 if prediccion_ajustada_f1 > prediccion_ajustada_f2 else f2
            confianza_ajustada = max(prediccion_ajustada_f1, prediccion_ajustada_f2) * 100
            
            print(f"\n🔧 PREDICCIÓN AJUSTADA (con contexto):")
            print(f"   Ganador: {ganador_ajustado}")
            print(f"   Confianza: {confianza_ajustada:.1f}%")
            print(f"   {f1}: {prediccion_ajustada_f1*100:.1f}%")
            print(f"   {f2}: {prediccion_ajustada_f2*100:.1f}%")
        
        # Advertencia
        if confiabilidad < 50:
            print(f"\n   ⚠️  ADVERTENCIA: Datos limitados. La predicción puede no ser confiable.")
        
        print(f"{'='*70}\n")
    
    def medir_eficacia(self, top=10):
        """Mide la precisión del modelo con diferentes métricas"""
        from sklearn.model_selection import cross_val_score
        from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score
        
        if not self.modelo:
            print("⚠ Modelo no entrenado")
            return
        
        print("\n" + "="*70)
        print("📊 MEDIDAS DE EFICACIA DEL MODELO")
        print("="*70)
        
        # Recrear datos de entrenamiento
        X = []
        y = []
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
                
                if outcome == 'W/L':
                    label = 1
                elif outcome == 'L/W':
                    label = 0
                else:
                    continue
                
                features = self.crear_features(f1, f2)
                if features is None:
                    continue
                
                X.append(features)
                y.append(label)
            except:
                continue
        
        X = np.array(X)
        y = np.array(y)
        X_scaled = self.scaler.transform(X)
        
        # 1. Precisión General
        precision = self.modelo.score(X_scaled, y)
        print(f"\n1️⃣  PRECISIÓN GENERAL: {precision*100:.2f}%")
        
        # 2. Cross-Validation (k-fold)
        cv_scores = cross_val_score(self.modelo, X_scaled, y, cv=5)
        print(f"\n2️⃣  VALIDACIÓN CRUZADA (5-fold):")
        print(f"   Scores: {[f'{s*100:.2f}%' for s in cv_scores]}")
        print(f"   Promedio: {cv_scores.mean()*100:.2f}% ± {cv_scores.std()*100:.2f}%")
        
        # 3. Predicciones
        y_pred = self.modelo.predict(X_scaled)
        y_pred_proba = self.modelo.predict_proba(X_scaled)
        
        # 4. Matriz de Confusión
        cm = confusion_matrix(y, y_pred)
        tn, fp, fn, tp = cm.ravel()
        
        print(f"\n3️⃣  MATRIZ DE CONFUSIÓN:")
        print(f"   Verdaderos Positivos (VP): {tp}")
        print(f"   Verdaderos Negativos (VN): {tn}")
        print(f"   Falsos Positivos (FP): {fp}")
        print(f"   Falsos Negativos (FN): {fn}")
        
        # 5. Métricas detalladas
        sensitivity = tp / (tp + fn) if (tp + fn) > 0 else 0
        specificity = tn / (tn + fp) if (tn + fp) > 0 else 0
        precision_metric = tp / (tp + fp) if (tp + fp) > 0 else 0
        f1 = 2 * (precision_metric * sensitivity) / (precision_metric + sensitivity) if (precision_metric + sensitivity) > 0 else 0
        
        print(f"\n4️⃣  MÉTRICAS DETALLADAS:")
        print(f"   Sensibilidad (Recall): {sensitivity*100:.2f}% - Capacidad de detectar victorias")
        print(f"   Especificidad: {specificity*100:.2f}% - Capacidad de detectar derrotas")
        print(f"   Precisión: {precision_metric*100:.2f}% - Exactitud de predicciones positivas")
        print(f"   F1-Score: {f1:.4f} - Balance entre precisión y recall")
        
        # 6. AUC-ROC
        try:
            auc_roc = roc_auc_score(y, y_pred_proba[:, 1])
            print(f"   AUC-ROC: {auc_roc:.4f} - Probabilidad de ranking correcto")
        except:
            print(f"   AUC-ROC: N/A")
        
        # 7. Importancia de Features
        feature_importance = self.modelo.feature_importances_
        importance_df = pd.DataFrame({
            'Feature': self.nombres_features,
            'Importancia': feature_importance
        }).sort_values('Importancia', ascending=False)
        
        print(f"\n5️⃣  IMPORTANCIA DE CARACTERÍSTICAS:")
        for idx, row in importance_df.iterrows():
            print(f"   {row['Feature']:25s}: {row['Importancia']*100:6.2f}%")
        
        print(f"\n{'='*70}\n")
    
    def backtest_predicciones(self, muestra=50):
        """Compara predicciones históricas con resultados reales"""
        print("\n" + "="*70)
        print("🔍 BACKTEST - Comparando predicciones con resultados reales")
        print("="*70)
        
        df_results = pd.read_csv('ufc_fight_results.csv')
        aciertos = 0
        total = 0
        confianzas_correctas = []
        confianzas_incorrectas = []
        
        for idx, row in df_results.head(muestra).iterrows():
            try:
                bout = str(row['BOUT']).strip()
                outcome = str(row['OUTCOME']).strip()
                
                if ' vs. ' not in bout:
                    continue
                
                f1, f2 = bout.split(' vs. ', 1)
                f1 = f1.strip()
                f2 = f2.strip()
                
                if outcome not in ['W/L', 'L/W']:
                    continue
                
                # Predicción
                features = self.crear_features(f1, f2)
                if features is None:
                    continue
                
                X = np.array([features])
                X_scaled = self.scaler.transform(X)
                prob = self.modelo.predict_proba(X_scaled)[0]
                pred = self.modelo.predict(X_scaled)[0]
                
                ganador_pred = f1 if pred == 1 else f2
                confianza = max(prob) * 100
                
                # Resultado real
                ganador_real = f1 if outcome == 'W/L' else f2
                
                # Comparar
                if ganador_pred == ganador_real:
                    aciertos += 1
                    confianzas_correctas.append(confianza)
                else:
                    confianzas_incorrectas.append(confianza)
                
                total += 1
                
            except:
                continue
        
        if total == 0:
            print("⚠ No hay datos para backtest")
            return
        
        accuracy = (aciertos / total) * 100
        
        print(f"\nResultados en {total} peleas:")
        print(f"  Aciertos: {aciertos}/{total} ({accuracy:.2f}%)")
        print(f"  Errores: {total-aciertos}/{total} ({100-accuracy:.2f}%)")
        
        if confianzas_correctas:
            print(f"\n  Confianza promedio (aciertos): {np.mean(confianzas_correctas):.2f}%")
        if confianzas_incorrectas:
            print(f"  Confianza promedio (errores): {np.mean(confianzas_incorrectas):.2f}%")
        
        print(f"\n{'='*70}\n")
        # Muestra mejores peleadores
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
    
    # Hacer predicciones
    peleadores = [p for p, s in predictor.stats_peleador.items() if s['peleas_totales'] >= 10][:10]
    
    if len(peleadores) >= 2:
        predictor.predecir_pelea(peleadores[0], peleadores[1])
        predictor.predecir_pelea(peleadores[2], peleadores[3])