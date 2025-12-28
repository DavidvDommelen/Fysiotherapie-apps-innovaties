import json
import os
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime
import numpy as np

class TrainingRapport:
    """
    Genereer voortgangsrapporten en grafieken voor side raise trainingen.
    """

    def __init__(self, data_file="training_data.json"):
        self.data_file = data_file
        self.training_data = self.load_data()

    def load_data(self):
        """
        Laad training data uit JSON bestand.
        """
        if not os.path.exists(self.data_file):
            print(f"Geen trainingsdata gevonden in {self.data_file}")
            return []

        with open(self.data_file, 'r') as f:
            try:
                data = json.load(f)
                return data
            except json.JSONDecodeError:
                print("Fout bij het lezen van trainingsdata")
                return []

    def print_samenvatting(self):
        """
        Print een tekstuele samenvatting van alle trainingen.
        """
        if not self.training_data:
            print("Geen trainingsdata beschikbaar")
            return

        print("\n" + "=" * 60)
        print("TRAINING SAMENVATTING - SIDE RAISES")
        print("=" * 60)

        # Bereken statistieken
        totaal_sessies = len(self.training_data)
        totaal_herhalingen = sum(s['totaal_herhalingen'] for s in self.training_data)
        gemiddelde_per_sessie = totaal_herhalingen / totaal_sessies if totaal_sessies > 0 else 0

        linker_totaal = sum(s['linker_arm_herhalingen'] for s in self.training_data)
        rechter_totaal = sum(s['rechter_arm_herhalingen'] for s in self.training_data)

        beste_sessie = max(self.training_data, key=lambda x: x['totaal_herhalingen'])

        print(f"\nTotaal aantal trainingen: {totaal_sessies}")
        print(f"Totaal aantal herhalingen: {totaal_herhalingen}")
        print(f"Gemiddeld per sessie: {gemiddelde_per_sessie:.1f} herhalingen")
        print(f"\nLinker arm totaal: {linker_totaal} herhalingen")
        print(f"Rechter arm totaal: {rechter_totaal} herhalingen")

        print(f"\nBeste sessie:")
        print(f"  Datum: {beste_sessie['datum']} om {beste_sessie['tijd']}")
        print(f"  Herhalingen: {beste_sessie['totaal_herhalingen']}")

        # Laatste 5 sessies
        print(f"\nLaatste 5 trainingen:")
        print("-" * 60)
        for sessie in self.training_data[-5:]:
            print(f"{sessie['datum']} | Links: {sessie['linker_arm_herhalingen']:2d} | "
                  f"Rechts: {sessie['rechter_arm_herhalingen']:2d} | "
                  f"Totaal: {sessie['totaal_herhalingen']:3d}")

        print("=" * 60 + "\n")

    def plot_voortgang(self):
        """
        Maak grafieken van de trainingsvoortgang.
        """
        if not self.training_data:
            print("Geen data om te plotten")
            return

        # Bereid data voor
        datums = []
        totaal_reps = []
        linker_reps = []
        rechter_reps = []

        for sessie in self.training_data:
            datum_str = f"{sessie['datum']} {sessie['tijd']}"
            datum = datetime.strptime(datum_str, '%Y-%m-%d %H:%M:%S')
            datums.append(datum)
            totaal_reps.append(sessie['totaal_herhalingen'])
            linker_reps.append(sessie['linker_arm_herhalingen'])
            rechter_reps.append(sessie['rechter_arm_herhalingen'])

        # Maak figure met 3 subplots
        fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(12, 10))
        fig.suptitle('Side Raise Training Voortgang', fontsize=16, fontweight='bold')

        # Plot 1: Totaal herhalingen per sessie
        ax1.plot(datums, totaal_reps, marker='o', linewidth=2, markersize=8,
                color='blue', label='Totaal herhalingen')
        ax1.fill_between(datums, totaal_reps, alpha=0.3, color='blue')
        ax1.set_ylabel('Aantal herhalingen', fontsize=12)
        ax1.set_title('Totaal Herhalingen per Training', fontsize=14)
        ax1.grid(True, alpha=0.3)
        ax1.legend()

        # Voeg trendlijn toe als er genoeg data is
        if len(datums) > 2:
            z = np.polyfit(range(len(totaal_reps)), totaal_reps, 1)
            p = np.poly1d(z)
            ax1.plot(datums, p(range(len(totaal_reps))), "--",
                    color='red', linewidth=2, label='Trendlijn', alpha=0.7)
            ax1.legend()

        # Plot 2: Linker vs Rechter arm
        ax2.plot(datums, linker_reps, marker='o', linewidth=2, markersize=8,
                color='green', label='Linker arm')
        ax2.plot(datums, rechter_reps, marker='s', linewidth=2, markersize=8,
                color='orange', label='Rechter arm')
        ax2.set_ylabel('Aantal herhalingen', fontsize=12)
        ax2.set_title('Linker vs Rechter Arm Vergelijking', fontsize=14)
        ax2.grid(True, alpha=0.3)
        ax2.legend()

        # Plot 3: Bar chart van laatste 10 sessies
        laatste_n = min(10, len(self.training_data))
        laatste_datums = [d.strftime('%d-%m') for d in datums[-laatste_n:]]
        laatste_links = linker_reps[-laatste_n:]
        laatste_rechts = rechter_reps[-laatste_n:]

        x = np.arange(len(laatste_datums))
        width = 0.35

        ax3.bar(x - width/2, laatste_links, width, label='Links', color='green', alpha=0.8)
        ax3.bar(x + width/2, laatste_rechts, width, label='Rechts', color='orange', alpha=0.8)
        ax3.set_ylabel('Aantal herhalingen', fontsize=12)
        ax3.set_title(f'Laatste {laatste_n} Trainingen - Detail', fontsize=14)
        ax3.set_xticks(x)
        ax3.set_xticklabels(laatste_datums, rotation=45)
        ax3.legend()
        ax3.grid(True, alpha=0.3, axis='y')

        # Format x-axis voor bovenste plots
        for ax in [ax1, ax2]:
            ax.xaxis.set_major_formatter(mdates.DateFormatter('%d-%m'))
            ax.xaxis.set_major_locator(mdates.AutoDateLocator())
            plt.setp(ax.xaxis.get_majorticklabels(), rotation=45)

        plt.tight_layout()

        # Sla grafiek op
        output_file = f"training_voortgang_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        plt.savefig(output_file, dpi=150, bbox_inches='tight')
        print(f"\nGrafiek opgeslagen als: {output_file}")

        plt.show()

    def plot_statistieken(self):
        """
        Maak extra statistische grafieken.
        """
        if not self.training_data:
            print("Geen data om te plotten")
            return

        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(14, 10))
        fig.suptitle('Trainings Statistieken', fontsize=16, fontweight='bold')

        # 1. Distribution van herhalingen
        alle_totalen = [s['totaal_herhalingen'] for s in self.training_data]
        ax1.hist(alle_totalen, bins=15, color='skyblue', edgecolor='black', alpha=0.7)
        ax1.axvline(np.mean(alle_totalen), color='red', linestyle='--',
                   linewidth=2, label=f'Gemiddelde: {np.mean(alle_totalen):.1f}')
        ax1.set_xlabel('Aantal herhalingen', fontsize=11)
        ax1.set_ylabel('Frequentie', fontsize=11)
        ax1.set_title('Verdeling Herhalingen per Sessie', fontsize=13)
        ax1.legend()
        ax1.grid(True, alpha=0.3)

        # 2. Pie chart Links vs Rechts
        totaal_links = sum(s['linker_arm_herhalingen'] for s in self.training_data)
        totaal_rechts = sum(s['rechter_arm_herhalingen'] for s in self.training_data)
        ax2.pie([totaal_links, totaal_rechts],
               labels=['Linker arm', 'Rechter arm'],
               autopct='%1.1f%%',
               colors=['green', 'orange'],
               startangle=90,
               textprops={'fontsize': 12})
        ax2.set_title('Verdeling Links vs Rechts (Totaal)', fontsize=13)

        # 3. Progressie index (verbetering over tijd)
        if len(self.training_data) >= 3:
            window_size = min(3, len(self.training_data))
            totalen = [s['totaal_herhalingen'] for s in self.training_data]
            moving_avg = []

            for i in range(len(totalen) - window_size + 1):
                window = totalen[i:i + window_size]
                moving_avg.append(sum(window) / window_size)

            ax3.plot(range(len(totalen)), totalen, 'o-', alpha=0.5,
                    label='Per sessie', color='lightblue')
            ax3.plot(range(window_size - 1, len(totalen)), moving_avg,
                    linewidth=3, label=f'{window_size}-sessie gemiddelde',
                    color='darkblue')
            ax3.set_xlabel('Sessie nummer', fontsize=11)
            ax3.set_ylabel('Herhalingen', fontsize=11)
            ax3.set_title('Voortschrijdend Gemiddelde', fontsize=13)
            ax3.legend()
            ax3.grid(True, alpha=0.3)

        # 4. Beste prestaties overzicht
        datums = [datetime.strptime(f"{s['datum']} {s['tijd']}", '%Y-%m-%d %H:%M:%S')
                 for s in self.training_data]
        totalen = [s['totaal_herhalingen'] for s in self.training_data]

        # Vind top 5 beste sessies
        top_5_indices = np.argsort(totalen)[-5:]
        top_5_datums = [datums[i].strftime('%d-%m') for i in top_5_indices]
        top_5_totalen = [totalen[i] for i in top_5_indices]

        colors = ['gold' if i == top_5_indices[-1] else 'silver' if i == top_5_indices[-2]
                 else 'peru' if i == top_5_indices[-3] else 'lightblue'
                 for i in top_5_indices]

        ax4.barh(top_5_datums, top_5_totalen, color=colors, edgecolor='black')
        ax4.set_xlabel('Aantal herhalingen', fontsize=11)
        ax4.set_title('Top 5 Beste Trainingen', fontsize=13)
        ax4.grid(True, alpha=0.3, axis='x')

        # Voeg waarden toe aan de bars
        for i, v in enumerate(top_5_totalen):
            ax4.text(v + 0.5, i, str(v), va='center', fontweight='bold')

        plt.tight_layout()

        # Sla grafiek op
        output_file = f"training_statistieken_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        plt.savefig(output_file, dpi=150, bbox_inches='tight')
        print(f"Statistieken grafiek opgeslagen als: {output_file}")

        plt.show()

    def genereer_volledig_rapport(self):
        """
        Genereer een volledig rapport met tekst en alle grafieken.
        """
        print("\n" + "🏋️  SIDE RAISE TRAINING RAPPORT 🏋️\n")
        self.print_samenvatting()

        if self.training_data:
            print("Grafieken worden gegenereerd...")
            self.plot_voortgang()
            self.plot_statistieken()
            print("\n✅ Rapport compleet!")
        else:
            print("Geen trainingsdata beschikbaar voor grafieken")

def main():
    """
    Hoofdfunctie voor het genereren van trainingsrapporten.
    """
    print("\n" + "=" * 60)
    print("SIDE RAISE TRAINING RAPPORT GENERATOR")
    print("=" * 60)

    rapport = TrainingRapport()

    if not rapport.training_data:
        print("\n⚠️  Geen trainingsdata gevonden!")
        print("Start eerst een training met 'side_raise_tracker.py'")
        return

    print("\nKies een optie:")
    print("1. Tekstuele samenvatting")
    print("2. Voortgangsgrafieken")
    print("3. Statistische grafieken")
    print("4. Volledig rapport (alles)")
    print("5. Afsluiten")

    keuze = input("\nJouw keuze (1-5): ").strip()

    if keuze == '1':
        rapport.print_samenvatting()
    elif keuze == '2':
        rapport.plot_voortgang()
    elif keuze == '3':
        rapport.plot_statistieken()
    elif keuze == '4':
        rapport.genereer_volledig_rapport()
    elif keuze == '5':
        print("Tot ziens!")
    else:
        print("Ongeldige keuze")

if __name__ == "__main__":
    main()
