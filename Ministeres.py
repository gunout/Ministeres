import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

class MinistereFinanceAnalyzer:
    def __init__(self, ministere_name):
        self.ministere = ministere_name
        self.colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#F9A602', '#6A0572', 
                      '#AB83A1', '#5CAB7D', '#2A9D8F', '#E76F51', '#264653']
        
        self.start_year = 1958  # Début de la 5ème République
        self.end_year = 2025
        
        # Configuration spécifique à chaque ministère
        self.config = self._get_ministere_config()
        
    def _get_ministere_config(self):
        """Retourne la configuration spécifique pour chaque ministère"""
        configs = {
            "Économie et Finances": {
                "budget_base": 45,
                "type": "régulateur",
                "specialites": ["fiscalite", "budget_etat", "regulation_economique", "investissements_publics"],
                "effectifs_base": 150000,
                "importance": "majeur"
            },
            "Intérieur": {
                "budget_base": 38,
                "type": "souverainete",
                "specialites": ["securite", "police", "gendarmerie", "collectivites_territoriales"],
                "effectifs_base": 250000,
                "importance": "majeur"
            },
            "Éducation Nationale": {
                "budget_base": 75,
                "type": "social",
                "specialites": ["enseignement", "recherche", "jeunesse", "formation"],
                "effectifs_base": 1000000,
                "importance": "majeur"
            },
            "Défense": {
                "budget_base": 40,
                "type": "souverainete",
                "specialites": ["armee", "defense_nationale", "industries_defense", "operations_exterieures"],
                "effectifs_base": 200000,
                "importance": "majeur"
            },
            "Santé": {
                "budget_base": 35,
                "type": "social",
                "specialites": ["hopitaux", "prevention", "assurance_maladie", "recherche_medicale"],
                "effectifs_base": 180000,
                "importance": "majeur"
            },
            "Justice": {
                "budget_base": 28,
                "type": "regalien",
                "specialites": ["tribunaux", "prisons", "legislation", "droit"],
                "effectifs_base": 80000,
                "importance": "moyen"
            },
            "Affaires Étrangères": {
                "budget_base": 22,
                "type": "souverainete",
                "specialites": ["diplomatie", "cooperation_internationale", "ambassades", "europe"],
                "effectifs_base": 15000,
                "importance": "majeur"
            },
            "Culture": {
                "budget_base": 12,
                "type": "culturel",
                "specialites": ["patrimoine", "arts", "medias", "creation"],
                "effectifs_base": 12000,
                "importance": "moyen"
            },
            "Transition Écologique": {
                "budget_base": 30,
                "type": "strategique",
                "specialites": ["environnement", "energie", "transport", "urbanisme"],
                "effectifs_base": 35000,
                "importance": "croissant"
            },
            "Travail": {
                "budget_base": 25,
                "type": "social",
                "specialites": ["emploi", "formation_professionnelle", "dialogue_social", "protection_sociale"],
                "effectifs_base": 20000,
                "importance": "moyen"
            },
            # Configuration par défaut pour les autres ministères
            "default": {
                "budget_base": 15,
                "type": "technique",
                "specialites": ["administration", "gestion", "coordination"],
                "effectifs_base": 10000,
                "importance": "mineur"
            }
        }
        
        return configs.get(self.ministere, configs["default"])
    
    def generate_financial_data(self):
        """Génère des données financières pour le ministère"""
        print(f"🏛️ Génération des données financières pour {self.ministere}...")
        
        # Créer une base de données annuelle
        dates = pd.date_range(start=f'{self.start_year}-01-01', 
                             end=f'{self.end_year}-12-31', freq='Y')
        
        data = {'Annee': [date.year for date in dates]}
        
        # Données d'effectifs
        data['Effectifs'] = self._simulate_effectifs(dates)
        data['Unites_Administratives'] = self._simulate_administrative_units(dates)
        
        # Budget ministériel
        data['Budget_Total'] = self._simulate_total_budget(dates)
        data['Credits_Fonctionnement'] = self._simulate_operating_credits(dates)
        data['Credits_Investissement'] = self._simulate_investment_credits(dates)
        data['Subventions_Europe'] = self._simulate_eu_grants(dates)
        data['Recettes_Propres'] = self._simulate_own_revenue(dates)
        
        # Dépenses ministérielles
        data['Depenses_Total'] = self._simulate_total_expenses(dates)
        data['Depenses_Personnel'] = self._simulate_staff_expenses(dates)
        data['Depenses_Equipement'] = self._simulate_equipment_expenses(dates)
        data['Depenses_Intervention'] = self._simulate_intervention_expenses(dates)
        data['Depenses_Subventions'] = self._simulate_subsidy_expenses(dates)
        
        # Indicateurs financiers
        data['Taux_Execution'] = self._simulate_execution_rate(dates)
        data['Ratio_Personnel'] = self._simulate_staff_ratio(dates)
        data['Efficacite_Budgetaire'] = self._simulate_budget_efficiency(dates)
        
        # Investissements sectoriels adaptés au ministère
        data['Investissement_Infrastructure'] = self._simulate_infrastructure_investment(dates)
        data['Investissement_Recherche'] = self._simulate_research_investment(dates)
        data['Investissement_Formation'] = self._simulate_training_investment(dates)
        data['Investissement_International'] = self._simulate_international_investment(dates)
        data['Investissement_Numerique'] = self._simulate_digital_investment(dates)
        
        df = pd.DataFrame(data)
        
        # Ajouter des tendances spécifiques au ministère
        self._add_ministerial_trends(df)
        
        return df
    
    def _simulate_effectifs(self, dates):
        """Simule les effectifs du ministère"""
        base_effectifs = self.config["effectifs_base"]
        
        effectifs = []
        for i, date in enumerate(dates):
            year = date.year
            
            # Évolution historique des effectifs selon les périodes politiques
            if 1958 <= year <= 1969:  # De Gaulle
                growth_rate = 0.028
            elif 1970 <= year <= 1974:  # Pompidou
                growth_rate = 0.025
            elif 1975 <= year <= 1981:  # Giscard
                growth_rate = 0.015
            elif 1982 <= year <= 1995:  # Mitterrand
                if year <= 1983:
                    growth_rate = 0.035  # Politique de relance
                else:
                    growth_rate = 0.008  # Riguer
            elif 1996 <= year <= 2002:  # Chirac
                growth_rate = 0.005
            elif 2003 <= year <= 2007:  # Chirac II
                growth_rate = -0.002  # Réduction
            elif 2008 <= year <= 2012:  # Sarkozy
                growth_rate = -0.015  # RGPP
            elif 2013 <= year <= 2017:  # Hollande
                growth_rate = -0.008
            elif 2018 <= year <= 2022:  # Macron I
                growth_rate = 0.003
            else:  # Macron II
                growth_rate = 0.005
                
            # Ajustement selon l'importance du ministère
            if self.config["importance"] == "majeur":
                growth_rate += 0.002
            elif self.config["importance"] == "croissant":
                growth_rate += 0.008
                
            growth = 1 + growth_rate * (i/2)
            effectifs.append(base_effectifs * growth)
        
        return effectifs
    
    def _simulate_administrative_units(self, dates):
        """Simule le nombre d'unités administratives"""
        base_units = max(50, self.config["effectifs_base"] / 2000)
        
        units = []
        for i, date in enumerate(dates):
            year = date.year
            
            if year <= 1980:
                growth_rate = 0.02
            elif year <= 2000:
                growth_rate = 0.01
            else:
                growth_rate = -0.005  # Rationalisation
                
            growth = 1 + growth_rate * (i/3)
            units.append(base_units * growth)
        
        return units
    
    def _simulate_total_budget(self, dates):
        """Simule le budget total du ministère"""
        base_budget = self.config["budget_base"]
        
        budget = []
        for i, date in enumerate(dates):
            year = date.year
            
            # Croissance historique du budget ministériel
            if 1958 <= year <= 1973:  # Trente Glorieuses
                growth_rate = 0.085
            elif 1974 <= year <= 1983:  # Chocs pétroliers
                growth_rate = 0.045
            elif 1984 <= year <= 1992:  # Désinflation
                growth_rate = 0.035
            elif 1993 <= year <= 2007:  # Maastricht et euro
                growth_rate = 0.025
            elif 2008 <= year <= 2013:  # Crise financière
                growth_rate = 0.015
            elif 2014 <= year <= 2019:  # Reprise
                growth_rate = 0.020
            else:  # COVID et relance
                growth_rate = 0.040
                
            # Ajustement selon l'importance du ministère
            if self.config["importance"] == "majeur":
                growth_rate += 0.005
            elif self.config["importance"] == "croissant":
                growth_rate += 0.010
                
            growth = 1 + growth_rate * (i/2)
            noise = np.random.normal(1, 0.06)
            budget.append(base_budget * growth * noise)
        
        return budget
    
    def _simulate_operating_credits(self, dates):
        """Simule les crédits de fonctionnement"""
        base_credits = self.config["budget_base"] * 0.65
        
        credits = []
        for i, date in enumerate(dates):
            growth = 1 + 0.028 * (i/2)
            noise = np.random.normal(1, 0.05)
            credits.append(base_credits * growth * noise)
        
        return credits
    
    def _simulate_investment_credits(self, dates):
        """Simule les crédits d'investissement"""
        base_credits = self.config["budget_base"] * 0.35
        
        credits = []
        for i, date in enumerate(dates):
            year = date.year
            
            # Plans d'investissement gouvernementaux
            if year in [1960, 1970, 1980, 1990, 2000, 2010, 2020]:
                multiplier = 1.6
            elif year in [1968, 1974, 1982, 1995, 2008, 2017]:
                multiplier = 0.8
            else:
                multiplier = 1.0
                
            growth = 1 + 0.032 * (i/2)
            noise = np.random.normal(1, 0.12)
            credits.append(base_credits * growth * multiplier * noise)
        
        return credits
    
    def _simulate_eu_grants(self, dates):
        """Simule les subventions européennes"""
        base_grants = self.config["budget_base"] * 0.08
        
        grants = []
        for i, date in enumerate(dates):
            year = date.year
            
            # Adhésion à la CEE/UE
            if year < 1973:
                multiplier = 0
            elif year < 1986:
                multiplier = 0.3
            elif year < 1993:
                multiplier = 0.7
            elif year < 2004:
                multiplier = 1.0
            elif year < 2007:
                multiplier = 1.2
            else:
                multiplier = 1.4
                
            growth = 1 + 0.025 * max(0, (year - 1973)/10)
            grants.append(base_grants * growth * multiplier)
        
        return grants
    
    def _simulate_own_revenue(self, dates):
        """Simule les recettes propres"""
        base_revenue = self.config["budget_base"] * 0.05
        
        revenue = []
        for i, date in enumerate(dates):
            year = date.year
            
            if year < 1990:
                multiplier = 0.5  # Faible autonomie financière
            else:
                multiplier = 1.0
                
            growth = 1 + 0.015 * max(0, (year - 1990)/10)
            noise = np.random.normal(1, 0.08)
            revenue.append(base_revenue * growth * multiplier * noise)
        
        return revenue
    
    def _simulate_total_expenses(self, dates):
        """Simule les dépenses totales"""
        base_expenses = self.config["budget_base"] * 0.98
        
        expenses = []
        for i, date in enumerate(dates):
            growth = 1 + 0.030 * (i/2)
            noise = np.random.normal(1, 0.05)
            expenses.append(base_expenses * growth * noise)
        
        return expenses
    
    def _simulate_staff_expenses(self, dates):
        """Simule les dépenses de personnel"""
        base_staff = self.config["budget_base"] * 0.55
        
        expenses = []
        for i, date in enumerate(dates):
            year = date.year
            
            # Évolution des rémunérations et effectifs
            if year <= 1980:
                growth_rate = 0.065
            elif year <= 2000:
                growth_rate = 0.035
            else:
                growth_rate = 0.018
                
            growth = 1 + growth_rate * (i/3)
            noise = np.random.normal(1, 0.04)
            expenses.append(base_staff * growth * noise)
        
        return expenses
    
    def _simulate_equipment_expenses(self, dates):
        """Simule les dépenses d'équipement"""
        base_equipment = self.config["budget_base"] * 0.25
        
        expenses = []
        for i, date in enumerate(dates):
            year = date.year
            
            if year in [1960, 1970, 1980, 1990, 2000, 2010, 2020]:
                multiplier = 1.8
            else:
                multiplier = 1.0
                
            growth = 1 + 0.025 * (i/2)
            noise = np.random.normal(1, 0.15)
            expenses.append(base_equipment * growth * multiplier * noise)
        
        return expenses
    
    def _simulate_intervention_expenses(self, dates):
        """Simule les dépenses d'intervention"""
        base_intervention = self.config["budget_base"] * 0.15
        
        expenses = []
        for i, date in enumerate(dates):
            growth = 1 + 0.022 * (i/2)
            noise = np.random.normal(1, 0.10)
            expenses.append(base_intervention * growth * noise)
        
        return expenses
    
    def _simulate_subsidy_expenses(self, dates):
        """Simule les dépenses de subventions"""
        base_subsidies = self.config["budget_base"] * 0.05
        
        expenses = []
        for i, date in enumerate(dates):
            year = date.year
            
            if year >= 1980:
                growth = 1 + 0.028 * max(0, (year - 1980)/10)
            else:
                growth = 1
                
            noise = np.random.normal(1, 0.12)
            expenses.append(base_subsidies * growth * noise)
        
        return expenses
    
    def _simulate_execution_rate(self, dates):
        """Simule le taux d'exécution du budget"""
        rates = []
        for i, date in enumerate(dates):
            year = date.year
            
            if year <= 1970:
                base_rate = 0.82  # Gestion moins efficiente
            elif year <= 1990:
                base_rate = 0.88
            elif year <= 2010:
                base_rate = 0.92
            else:
                base_rate = 0.95  # Gestion plus moderne
                
            noise = np.random.normal(1, 0.03)
            rates.append(base_rate * noise)
        
        return rates
    
    def _simulate_staff_ratio(self, dates):
        """Simule le ratio de dépenses de personnel"""
        ratios = []
        for i, date in enumerate(dates):
            year = date.year
            
            if year <= 1980:
                base_ratio = 0.62  # Forte part du personnel
            elif year <= 2000:
                base_ratio = 0.58
            else:
                base_ratio = 0.52  # Rationalisation
                
            noise = np.random.normal(1, 0.04)
            ratios.append(base_ratio * noise)
        
        return ratios
    
    def _simulate_budget_efficiency(self, dates):
        """Simule l'efficacité budgétaire"""
        efficiencies = []
        for i, date in enumerate(dates):
            year = date.year
            
            if year <= 1970:
                base_efficiency = 0.75
            elif year <= 1990:
                base_efficiency = 0.82
            elif year <= 2010:
                base_efficiency = 0.88
            else:
                base_efficiency = 0.92
                
            noise = np.random.normal(1, 0.05)
            efficiencies.append(base_efficiency * noise)
        
        return efficiencies
    
    def _simulate_infrastructure_investment(self, dates):
        """Simule l'investissement en infrastructure"""
        base_investment = self.config["budget_base"] * 0.12
        
        multiplier = 1.8 if "infrastructure" in self.config["specialites"] else 0.7
        
        investment = []
        for i, date in enumerate(dates):
            year = date.year
            
            if year in [1960, 1970, 1980, 1990, 2000, 2010, 2020]:
                year_multiplier = 2.2
            else:
                year_multiplier = 1.0
                
            growth = 1 + 0.025 * max(0, (year - 1960)/10)
            noise = np.random.normal(1, 0.16)
            investment.append(base_investment * growth * year_multiplier * multiplier * noise)
        
        return investment
    
    def _simulate_research_investment(self, dates):
        """Simule l'investissement en recherche"""
        base_investment = self.config["budget_base"] * 0.08
        
        multiplier = 2.0 if "recherche" in self.config["specialites"] else 0.6
        
        investment = []
        for i, date in enumerate(dates):
            year = date.year
            
            if year >= 1980:
                growth = 1 + 0.035 * max(0, (year - 1980)/10)
            else:
                growth = 1
                
            noise = np.random.normal(1, 0.18)
            investment.append(base_investment * growth * multiplier * noise)
        
        return investment
    
    def _simulate_training_investment(self, dates):
        """Simule l'investissement en formation"""
        base_investment = self.config["budget_base"] * 0.06
        
        multiplier = 1.6 if "formation" in self.config["specialites"] else 0.8
        
        investment = []
        for i, date in enumerate(dates):
            year = date.year
            
            if year >= 1970:
                growth = 1 + 0.028 * max(0, (year - 1970)/10)
            else:
                growth = 1
                
            noise = np.random.normal(1, 0.14)
            investment.append(base_investment * growth * multiplier * noise)
        
        return investment
    
    def _simulate_international_investment(self, dates):
        """Simule l'investissement international"""
        base_investment = self.config["budget_base"] * 0.04
        
        multiplier = 2.2 if "international" in self.config["specialites"] else 0.5
        
        investment = []
        for i, date in enumerate(dates):
            year = date.year
            
            if year >= 1990:
                growth = 1 + 0.040 * max(0, (year - 1990)/10)
            else:
                growth = 1
                
            noise = np.random.normal(1, 0.20)
            investment.append(base_investment * growth * multiplier * noise)
        
        return investment
    
    def _simulate_digital_investment(self, dates):
        """Simule l'investissement numérique"""
        base_investment = self.config["budget_base"] * 0.05
        
        multiplier = 1.8 if "numerique" in self.config["specialites"] else 0.9
        
        investment = []
        for i, date in enumerate(dates):
            year = date.year
            
            if year >= 2000:
                growth = 1 + 0.085 * max(0, (year - 2000)/10)
            else:
                growth = 1
                
            noise = np.random.normal(1, 0.22)
            investment.append(base_investment * growth * multiplier * noise)
        
        return investment
    
    def _add_ministerial_trends(self, df):
        """Ajoute des tendances ministérielles réalistes"""
        for i, row in df.iterrows():
            year = row['Annee']
            
            # Début de la 5ème République (1958-1962)
            if 1958 <= year <= 1962:
                df.loc[i, 'Budget_Total'] *= 1.3  # Forte croissance initiale
                df.loc[i, 'Investissement_Infrastructure'] *= 1.6
            
            # Plan Calcul et indépendance technologique (1966-1970)
            if 1966 <= year <= 1970:
                df.loc[i, 'Investissement_Recherche'] *= 1.4
                df.loc[i, 'Investissement_Infrastructure'] *= 1.3
            
            # Chocs pétroliers (1973-1975)
            if 1973 <= year <= 1975:
                df.loc[i, 'Budget_Total'] *= 0.92
                df.loc[i, 'Credits_Investissement'] *= 0.85
            
            # Alternance politique 1981
            if year == 1981:
                if "social" in self.config["type"]:
                    df.loc[i, 'Budget_Total'] *= 1.25
                    df.loc[i, 'Depenses_Intervention'] *= 1.4
            
            # Tournant de la rigueur 1983
            if year == 1983:
                df.loc[i, 'Credits_Investissement'] *= 0.88
                df.loc[i, 'Depenses_Personnel'] *= 0.95
            
            # Maastricht et critères de convergence (1992-1997)
            if 1992 <= year <= 1997:
                df.loc[i, 'Budget_Total'] *= 0.96
                df.loc[i, 'Ratio_Personnel'] *= 0.98
            
            # Passage à l'euro (1999-2002)
            if 1999 <= year <= 2002:
                df.loc[i, 'Investissement_Numerique'] *= 1.3
                df.loc[i, 'Taux_Execution'] *= 1.05
            
            # Crise financière mondiale (2008-2009)
            if 2008 <= year <= 2009:
                df.loc[i, 'Budget_Total'] *= 0.94
                df.loc[i, 'Credits_Investissement'] *= 0.78
            
            # RGPP (2008-2012) - Révision générale des politiques publiques
            if 2008 <= year <= 2012:
                df.loc[i, 'Effectifs'] *= 0.98
                df.loc[i, 'Ratio_Personnel'] *= 0.96
            
            # COVID-19 (2020-2021)
            if 2020 <= year <= 2021:
                if "sante" in self.config["specialites"] or "social" in self.config["type"]:
                    df.loc[i, 'Budget_Total'] *= 1.35
                    df.loc[i, 'Depenses_Intervention'] *= 1.8
                else:
                    df.loc[i, 'Budget_Total'] *= 0.92
            
            # Plan France Relance (2021-2022)
            if 2021 <= year <= 2022:
                df.loc[i, 'Credits_Investissement'] *= 1.25
                df.loc[i, 'Investissement_Infrastructure'] *= 1.4
                df.loc[i, 'Investissement_Numerique'] *= 1.6
    
    def create_financial_analysis(self, df):
        """Crée une analyse complète des finances ministérielles"""
        plt.style.use('seaborn-v0_8')
        fig = plt.figure(figsize=(20, 24))
        
        # 1. Évolution du budget et des dépenses
        ax1 = plt.subplot(4, 2, 1)
        self._plot_budget_expenses(df, ax1)
        
        # 2. Structure du budget
        ax2 = plt.subplot(4, 2, 2)
        self._plot_budget_structure(df, ax2)
        
        # 3. Structure des dépenses
        ax3 = plt.subplot(4, 2, 3)
        self._plot_expenses_structure(df, ax3)
        
        # 4. Investissements ministériels
        ax4 = plt.subplot(4, 2, 4)
        self._plot_investments(df, ax4)
        
        # 5. Effectifs et productivité
        ax5 = plt.subplot(4, 2, 5)
        self._plot_staff_productivity(df, ax5)
        
        # 6. Indicateurs de performance
        ax6 = plt.subplot(4, 2, 6)
        self._plot_performance_indicators(df, ax6)
        
        # 7. Évolution des effectifs
        ax7 = plt.subplot(4, 2, 7)
        self._plot_staff_evolution(df, ax7)
        
        # 8. Investissements sectoriels
        ax8 = plt.subplot(4, 2, 8)
        self._plot_sectorial_investments(df, ax8)
        
        plt.suptitle(f'Analyse des Finances du {self.ministere} - 5ème République ({self.start_year}-{self.end_year})', 
                    fontsize=16, fontweight='bold')
        plt.tight_layout()
        plt.savefig(f'{self.ministere.replace(" ", "_")}_financial_analysis.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        # Générer les insights
        self._generate_financial_insights(df)
    
    def _plot_budget_expenses(self, df, ax):
        """Plot de l'évolution du budget et des dépenses"""
        ax.plot(df['Annee'], df['Budget_Total'], label='Budget Total', 
               linewidth=2, color='#2A9D8F', alpha=0.8)
        ax.plot(df['Annee'], df['Depenses_Total'], label='Dépenses Total', 
               linewidth=2, color='#E76F51', alpha=0.8)
        
        ax.set_title('Évolution du Budget et des Dépenses (Mds€)', 
                    fontsize=12, fontweight='bold')
        ax.set_ylabel('Montants (Mds€)')
        ax.legend()
        ax.grid(True, alpha=0.3)
    
    def _plot_budget_structure(self, df, ax):
        """Plot de la structure du budget"""
        years = df['Annee']
        width = 0.8
        
        bottom = np.zeros(len(years))
        categories = ['Credits_Fonctionnement', 'Credits_Investissement', 'Subventions_Europe', 'Recettes_Propres']
        colors = ['#264653', '#2A9D8F', '#E76F51', '#F9A602']
        labels = ['Crédits Fonctionnement', 'Crédits Investissement', 'Subventions Europe', 'Recettes Propres']
        
        for i, category in enumerate(categories):
            ax.bar(years, df[category], width, label=labels[i], bottom=bottom, color=colors[i])
            bottom += df[category]
        
        ax.set_title('Structure du Budget (Mds€)', fontsize=12, fontweight='bold')
        ax.set_ylabel('Montants (Mds€)')
        ax.legend()
        ax.grid(True, alpha=0.3, axis='y')
    
    def _plot_expenses_structure(self, df, ax):
        """Plot de la structure des dépenses"""
        years = df['Annee']
        width = 0.8
        
        bottom = np.zeros(len(years))
        categories = ['Depenses_Personnel', 'Depenses_Equipement', 'Depenses_Intervention', 'Depenses_Subventions']
        colors = ['#264653', '#2A9D8F', '#E76F51', '#F9A602']
        labels = ['Personnel', 'Équipement', 'Intervention', 'Subventions']
        
        for i, category in enumerate(categories):
            ax.bar(years, df[category], width, label=labels[i], bottom=bottom, color=colors[i])
            bottom += df[category]
        
        ax.set_title('Structure des Dépenses (Mds€)', fontsize=12, fontweight='bold')
        ax.set_ylabel('Montants (Mds€)')
        ax.legend()
        ax.grid(True, alpha=0.3, axis='y')
    
    def _plot_investments(self, df, ax):
        """Plot des investissements ministériels"""
        ax.plot(df['Annee'], df['Investissement_Infrastructure'], label='Infrastructure', 
               linewidth=2, color='#264653', alpha=0.8)
        ax.plot(df['Annee'], df['Investissement_Recherche'], label='Recherche', 
               linewidth=2, color='#2A9D8F', alpha=0.8)
        ax.plot(df['Annee'], df['Investissement_Formation'], label='Formation', 
               linewidth=2, color='#E76F51', alpha=0.8)
        ax.plot(df['Annee'], df['Investissement_International'], label='International', 
               linewidth=2, color='#F9A602', alpha=0.8)
        ax.plot(df['Annee'], df['Investissement_Numerique'], label='Numérique', 
               linewidth=2, color='#6A0572', alpha=0.8)
        
        ax.set_title('Répartition des Investissements (Mds€)', fontsize=12, fontweight='bold')
        ax.set_ylabel('Montants (Mds€)')
        ax.legend()
        ax.grid(True, alpha=0.3)
    
    def _plot_staff_productivity(self, df, ax):
        """Plot des effectifs et productivité"""
        # Effectifs
        ax.bar(df['Annee'], df['Effectifs']/1000, label='Effectifs (milliers)', 
              color='#264653', alpha=0.7)
        
        ax.set_title('Effectifs et Productivité Budgétaire', fontsize=12, fontweight='bold')
        ax.set_ylabel('Effectifs (milliers)', color='#264653')
        ax.tick_params(axis='y', labelcolor='#264653')
        ax.grid(True, alpha=0.3, axis='y')
        
        # Efficacité budgétaire en second axe
        ax2 = ax.twinx()
        ax2.plot(df['Annee'], df['Efficacite_Budgetaire'], label='Efficacité Budgétaire', 
                linewidth=3, color='#E76F51')
        ax2.set_ylabel('Efficacité Budgétaire', color='#E76F51')
        ax2.tick_params(axis='y', labelcolor='#E76F51')
        
        # Combiner les légendes
        lines1, labels1 = ax.get_legend_handles_labels()
        lines2, labels2 = ax2.get_legend_handles_labels()
        ax.legend(lines1 + lines2, labels1 + labels2, loc='upper left')
    
    def _plot_performance_indicators(self, df, ax):
        """Plot des indicateurs de performance"""
        # Taux d'exécution
        ax.bar(df['Annee'], df['Taux_Execution']*100, label='Taux d\'Exécution (%)', 
              color='#2A9D8F', alpha=0.7)
        
        ax.set_title('Indicateurs de Performance', fontsize=12, fontweight='bold')
        ax.set_ylabel('Taux d\'Exécution (%)', color='#2A9D8F')
        ax.tick_params(axis='y', labelcolor='#2A9D8F')
        ax.grid(True, alpha=0.3, axis='y')
        
        # Ratio personnel en second axe
        ax2 = ax.twinx()
        ax2.plot(df['Annee'], df['Ratio_Personnel']*100, label='Ratio Personnel (%)', 
                linewidth=3, color='#F9A602')
        ax2.set_ylabel('Ratio Personnel (%)', color='#F9A602')
        ax2.tick_params(axis='y', labelcolor='#F9A602')
        
        # Combiner les légendes
        lines1, labels1 = ax.get_legend_handles_labels()
        lines2, labels2 = ax2.get_legend_handles_labels()
        ax.legend(lines1 + lines2, labels1 + labels2, loc='upper left')
    
    def _plot_staff_evolution(self, df, ax):
        """Plot de l'évolution des effectifs"""
        ax.plot(df['Annee'], df['Effectifs']/1000, label='Effectifs (milliers)', 
               linewidth=2, color='#264653', alpha=0.8)
        
        ax.set_title('Évolution des Effectifs', fontsize=12, fontweight='bold')
        ax.set_ylabel('Effectifs (milliers)', color='#264653')
        ax.tick_params(axis='y', labelcolor='#264653')
        ax.grid(True, alpha=0.3)
        
        # Unités administratives en second axe
        ax2 = ax.twinx()
        ax2.plot(df['Annee'], df['Unites_Administratives'], label='Unités Administratives', 
                linewidth=2, color='#E76F51', alpha=0.8)
        ax2.set_ylabel('Unités Administratives', color='#E76F51')
        ax2.tick_params(axis='y', labelcolor='#E76F51')
        
        # Combiner les légendes
        lines1, labels1 = ax.get_legend_handles_labels()
        lines2, labels2 = ax2.get_legend_handles_labels()
        ax.legend(lines1 + lines2, labels1 + labels2, loc='upper left')
    
    def _plot_sectorial_investments(self, df, ax):
        """Plot des investissements sectoriels"""
        years = df['Annee']
        width = 0.8
        
        bottom = np.zeros(len(years))
        categories = ['Investissement_Infrastructure', 'Investissement_Recherche', 
                     'Investissement_Formation', 'Investissement_International', 
                     'Investissement_Numerique']
        
        colors = ['#264653', '#2A9D8F', '#E76F51', '#F9A602', '#6A0572']
        labels = ['Infrastructure', 'Recherche', 'Formation', 'International', 'Numérique']
        
        for i, category in enumerate(categories):
            ax.bar(years, df[category], width, label=labels[i], bottom=bottom, color=colors[i])
            bottom += df[category]
        
        ax.set_title('Répartition Sectorielle des Investissements (Mds€)', fontsize=12, fontweight='bold')
        ax.set_ylabel('Montants (Mds€)')
        ax.legend()
        ax.grid(True, alpha=0.3, axis='y')
    
    def _generate_financial_insights(self, df):
        """Génère des insights analytiques adaptés aux ministères"""
        print(f"🏛️ INSIGHTS ANALYTIQUES - {self.ministere} (5ème République)")
        print("=" * 60)
        
        # 1. Statistiques de base
        print("\n1. 📈 STATISTIQUES GÉNÉRALES:")
        avg_budget = df['Budget_Total'].mean()
        avg_expenses = df['Depenses_Total'].mean()
        avg_staff = df['Effectifs'].mean()
        avg_execution = df['Taux_Execution'].mean() * 100
        
        print(f"Budget moyen annuel: {avg_budget:.2f} Mds€")
        print(f"Dépenses moyennes annuelles: {avg_expenses:.2f} Mds€")
        print(f"Effectifs moyens: {avg_staff:,.0f} agents")
        print(f"Taux d'exécution moyen: {avg_execution:.1f}%")
        
        # 2. Croissance historique
        print("\n2. 📊 ÉVOLUTION HISTORIQUE:")
        budget_growth = ((df['Budget_Total'].iloc[-1] / 
                         df['Budget_Total'].iloc[0]) - 1) * 100
        staff_growth = ((df['Effectifs'].iloc[-1] / 
                        df['Effectifs'].iloc[0]) - 1) * 100
        
        print(f"Évolution du budget ({self.start_year}-{self.end_year}): {budget_growth:.1f}%")
        print(f"Évolution des effectifs ({self.start_year}-{self.end_year}): {staff_growth:.1f}%")
        
        # 3. Structure financière
        print("\n3. 📋 STRUCTURE FINANCIÈRE:")
        operating_share = (df['Credits_Fonctionnement'].mean() / df['Budget_Total'].mean()) * 100
        investment_share = (df['Credits_Investissement'].mean() / df['Budget_Total'].mean()) * 100
        staff_share = (df['Depenses_Personnel'].mean() / df['Depenses_Total'].mean()) * 100
        
        print(f"Part du fonctionnement dans le budget: {operating_share:.1f}%")
        print(f"Part de l'investissement dans le budget: {investment_share:.1f}%")
        print(f"Part des dépenses de personnel: {staff_share:.1f}%")
        
        # 4. Performance et efficacité
        print("\n4. 🎯 PERFORMANCE ET EFFICACITÉ:")
        avg_efficiency = df['Efficacite_Budgetaire'].mean() * 100
        last_execution = df['Taux_Execution'].iloc[-1] * 100
        
        print(f"Efficacité budgétaire moyenne: {avg_efficiency:.1f}%")
        print(f"Taux d'exécution final: {last_execution:.1f}%")
        
        # 5. Spécificités du ministère
        print(f"\n5. 🌟 SPÉCIFICITÉS DU {self.ministere.upper()}:")
        print(f"Type de ministère: {self.config['type']}")
        print(f"Spécialités: {', '.join(self.config['specialites'])}")
        print(f"Importance: {self.config['importance']}")
        
        # 6. Événements marquants de la 5ème République
        print("\n6. 📅 ÉVÉNEMENTS MARQUANTS DE LA 5ÈME RÉPUBLIQUE:")
        print("• 1958-1962: Début de la 5ème République et construction institutionnelle")
        print("• 1966-1970: Plan Calcul et indépendance technologique")
        print("• 1973-1975: Chocs pétroliers et crise économique")
        print("• 1981: Alternance politique et nouvelles politiques sociales")
        print("• 1983: Tournant de la rigueur budgétaire")
        print("• 1992-1997: Maastricht et critères de convergence")
        print("• 2008-2009: Crise financière mondiale et RGPP")
        print("• 2020-2021: Crise COVID-19 et plans de soutien")
        print("• 2021-2022: Plan France Relance")
        
        # 7. Recommandations stratégiques
        print("\n7. 💡 RECOMMANDATIONS STRATÉGIQUES:")
        if "recherche" in self.config["specialites"]:
            print("• Renforcer l'investissement dans la R&D et l'innovation")
            print("• Développer les partenariats public-privé")
        if "international" in self.config["specialites"]:
            print("• Consolider la position diplomatique française")
            print("• Développer la coopération européenne et internationale")
        if "numerique" in self.config["specialites"]:
            print("• Accélérer la transformation numérique des services")
            print("• Renforcer la cybersécurité et la souveraineté numérique")
        print("• Optimiser la gestion des ressources humaines")
        print("• Améliorer l'efficience des processus administratifs")
        print("• Développer l'évaluation des politiques publiques")
        print("• Renforcer la transparence et la redevabilité")

def main():
    """Fonction principale pour les ministères"""
    # Liste des principaux ministères de la 5ème République
    ministeres = [
        "Économie et Finances", "Intérieur", "Éducation Nationale", "Défense",
        "Santé", "Justice", "Affaires Étrangères", "Culture", 
        "Transition Écologique", "Travail", "Agriculture", "Outre-Mer",
        "Égalité Femmes-Hommes", "Sports", "Recherche"
    ]
    
    print("🏛️ ANALYSE DES FINANCES MINISTÉRIELLES - 5ÈME RÉPUBLIQUE (1958-2025)")
    print("=" * 60)
    
    # Demander à l'utilisateur de choisir un ministère
    print("Liste des ministères disponibles:")
    for i, ministere in enumerate(ministeres, 1):
        print(f"{i}. {ministere}")
    
    try:
        choix = int(input("\nChoisissez le numéro du ministère à analyser: "))
        if choix < 1 or choix > len(ministeres):
            raise ValueError
        ministere_selectionne = ministeres[choix-1]
    except (ValueError, IndexError):
        print("Choix invalide. Sélection du Ministère de l'Économie et des Finances par défaut.")
        ministere_selectionne = "Économie et Finances"
    
    # Initialiser l'analyseur
    analyzer = MinistereFinanceAnalyzer(ministere_selectionne)
    
    # Générer les données
    financial_data = analyzer.generate_financial_data()
    
    # Sauvegarder les données
    output_file = f'{ministere_selectionne.replace(" ", "_")}_financial_data_1958_2025.csv'
    financial_data.to_csv(output_file, index=False)
    print(f"💾 Données sauvegardées: {output_file}")
    
    # Aperçu des données
    print("\n👀 Aperçu des données:")
    print(financial_data[['Annee', 'Effectifs', 'Budget_Total', 'Depenses_Total', 'Taux_Execution']].head())
    
    # Créer l'analyse
    print("\n📈 Création de l'analyse financière...")
    analyzer.create_financial_analysis(financial_data)
    
    print(f"\n✅ Analyse des finances du {ministere_selectionne} terminée!")
    print(f"📊 Période: {analyzer.start_year}-{analyzer.end_year}")
    print("📦 Données: Budget, effectifs, dépenses, performance")

if __name__ == "__main__":
    main()