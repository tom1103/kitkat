# 9.5 Pic de tension sur le moteur

## Quand un transistor est activé dans le pont de l'onduleur, la tension appliquée au moteur augmente selon un rapport dU/dt dépendant :

- du câble moteur (type, section, longueur, blindage ou non)

- et des inductions.

L'auto-induction provoque un pic de tension moteur UPOINTE avant de se stabiliser à un niveau déterminé par la tension présente dans le circuit intermédiaire. Le temps de montée et la tension de pointe UPOINTE influencent tous deux la durée de vie du moteur. Une tension de pointe trop élevée affecte principalement les moteurs dépourvus de papier d'isolation de phase. Sur les câbles de moteur de faible longueur (quelques mètres), le temps de montée et la tension de pointe seront plutôt faibles. Sur les câbles moteur de grande longueur (100 m), le temps de montée et la tension de pointe augmentent.

Sur les moteurs sans papier d'isolation de phase ou autre renforcement d'isolation convenant à un fonctionnement avec alimentation de tension (par exemple un variateur de fréquence), placer un filtre sinus à la sortie du variateur de fréquence.

Pour obtenir les valeurs approximatives des longueurs de câble et des tensions qui ne sont pas mentionnées ciaprès, utiliser les règles empiriques suivantes :

1. Le temps de montée augmente/diminue proportionnellement à la longueur de câble.

2. UPIC = tension continue circuit intermédiaire x 1,9 (tension continue circuit intermédiaire = tension d'alimentation x 1,35).

3. dU / dt = 0.8 × UPIC Temps de montée

Les données sont mesurées conformément à la norme CEI 60034-17.

Les longueurs de câbles sont exprimées en mètres.

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Longueur de câble [m]</strong></th><th><strong>Tension secteur [V]</strong></th><th><strong>Temps de montée [</strong>μ<strong>s]</strong></th><th><strong>Vpic</strong><br><strong>[kV]</strong></th><th><strong>dU/dt</strong><br><strong>[kV/</strong>μ<strong>s]</strong></th></tr>
<tr><td>36</td><td>240</td><td>0,226</td><td>0,616</td><td>2,142</td></tr>
<tr><td>50</td><td>240</td><td>0,262</td><td>0,626</td><td>1,908</td></tr>
<tr><td>100</td><td>240</td><td>0,650</td><td>0,614</td><td>0,757</td></tr>
<tr><td>150</td><td>240</td><td>0,745</td><td>0,612</td><td>0,655</td></tr>
</table>
</div>

**Tableau 9.11 Variateur de fréquence, P5K5, T2**

<span id="page-184"></span>

## Spécifications générales et... Manuel de configuration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Longueur</strong><br><strong>de câble [m]</strong></th><th><strong>Tension</strong><br><strong>secteur [V]</strong></th><th><strong>Temps de montée</strong><br><strong>[</strong>μ<strong>s]</strong></th><th><strong>Vpic</strong><br><strong>[kV]</strong></th><th><strong>dU/dt</strong><br><strong>[kV/</strong>μ<strong>s]</strong></th></tr>
<tr><td>5</td><td>230</td><td>0,13</td><td>0,510</td><td>3,090</td></tr>
<tr><td>50</td><td>230</td><td>0,23</td><td>0,590</td><td>2,034</td></tr>
<tr><td>100</td><td>230</td><td>0,54</td><td>0,580</td><td>0,865</td></tr>
<tr><td>150</td><td>230</td><td>0,66</td><td>0,560</td><td>0,674</td></tr>
</table>
</div>

**Tableau 9.12 Variateur de fréquence, P7K5, T2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Longueur</strong><br><strong>de câble [m]</strong></th><th></th><th><strong>Temps de montée</strong><br><strong>[</strong>μ<strong>s]</strong></th><th><strong>Vpic</strong><br><strong>[kV]</strong></th><th><strong>dU/dt</strong><br><strong>[kV/</strong>μ<strong>s]</strong></th></tr>
<tr><td>36</td><td>240</td><td>0,264</td><td>0,624</td><td>1,894</td></tr>
<tr><td>136</td><td>240</td><td>0,536</td><td>0,596</td><td>0,896</td></tr>
<tr><td>150</td><td>240</td><td>0,568</td><td>0,568</td><td>0,806</td></tr>
</table>
</div>

**Tableau 9.13 Variateur de fréquence, P11K, T2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Longueur</strong><br><strong>de câble [m]</strong></th><th><strong>Tension</strong><br><strong>secteur [V]</strong></th><th><strong>Temps de montée</strong><br><strong>[</strong>μ<strong>s]</strong></th><th><strong>Vpic</strong><br><strong>[kV]</strong></th><th><strong>dU/dt</strong><br><strong>[kV/</strong>μ<strong>s]</strong></th></tr>
<tr><td>30</td><td>240</td><td>0,556</td><td>0,650</td><td>0,935</td></tr>
<tr><td>100</td><td>240</td><td>0,592</td><td>0,594</td><td>0,807</td></tr>
<tr><td>150</td><td>240</td><td>0,708</td><td>0,575</td><td>0,669</td></tr>
</table>
</div>

**Tableau 9.14 Variateur de fréquence, P15K, T2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Longueur</strong><br><strong>de câble [m]</strong></th><th><strong>Tension</strong><br><strong>secteur [V]</strong></th><th><strong>Temps de montée</strong><br><strong>[</strong>μ<strong>s]</strong></th><th><strong>Vpic</strong><br><strong>[kV]</strong></th><th><strong>dU/dt</strong><br><strong>[kV/</strong>μ<strong>s]</strong></th></tr>
<tr><td>36</td><td>240</td><td>0,244</td><td>0,608</td><td>1,993</td></tr>
<tr><td>136</td><td>240</td><td>0,568</td><td>0,580</td><td>0,832</td></tr>
<tr><td>150</td><td>240</td><td>0,720</td><td>0,574</td><td>0,661</td></tr>
</table>
</div>

**Tableau 9.15 Variateur de fréquence, P18K, T2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Longueur</strong><br><strong>de câble [m]</strong></th><th><strong>Tension</strong><br><strong>secteur [V]</strong></th><th><strong>Temps de montée</strong><br><strong>[</strong>μ<strong>s]</strong></th><th><strong>Vpic</strong><br><strong>[kV]</strong></th><th><strong>dU/dt</strong><br><strong>[kV/</strong>μ<strong>s]</strong></th></tr>
<tr><td>36</td><td>240</td><td>0,244</td><td>0,608</td><td>1,993</td></tr>
<tr><td>136</td><td>240</td><td>0,560</td><td>0,580</td><td>0,832</td></tr>
<tr><td>150</td><td>240</td><td>0,720</td><td>0,574</td><td>0,661</td></tr>
</table>
</div>

**Tableau 9.16 Variateur de fréquence, P22K, T2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Longueur</strong><br><strong>de câble [m]</strong></th><th><strong>Tension</strong><br><strong>secteur [V]</strong></th><th><strong>Temps de montée</strong><br><strong>[</strong>μ<strong>s]</strong></th><th><strong>Vpic</strong><br><strong>[kV]</strong></th><th><strong>dU/dt</strong><br><strong>[kV/</strong>μ<strong>s]</strong></th></tr>
<tr><td>15</td><td>240</td><td>0,194</td><td>0,626</td><td>2,581</td></tr>
<tr><td>50</td><td>240</td><td>0,252</td><td>0,574</td><td>1,929</td></tr>
<tr><td>150</td><td>240</td><td>0,444</td><td>0,538</td><td>0,977</td></tr>
</table>
</div>

**Tableau 9.17 Variateur de fréquence, P30K, T2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Longueur</strong><br><strong>de câble [m]</strong></th><th><strong>Tension</strong><br><strong>secteur [V]</strong></th><th><strong>Temps de montée</strong><br><strong>[</strong>μ<strong>s]</strong></th><th><strong>Vpic</strong><br><strong>[kV]</strong></th><th><strong>dU/dt</strong><br><strong>[kV/</strong>μ<strong>s]</strong></th></tr>
<tr><td>30</td><td>240</td><td>0,300</td><td>0,598</td><td>1,593</td></tr>
<tr><td>100</td><td>240</td><td>0,536</td><td>0,566</td><td>0,843</td></tr>
<tr><td>150</td><td>240</td><td>0,776</td><td>0,546</td><td>0,559</td></tr>
</table>
</div>

<span id="page-185"></span>

## Spécifications générales et... Manuel de configuration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Longueur</strong><br><strong>de câble [m]</strong></th><th><strong>Tension</strong><br><strong>secteur [V]</strong></th><th><strong>Temps de montée</strong><br><strong>[</strong>μ<strong>s]</strong></th><th><strong>Vpic</strong><br><strong>[kV]</strong></th><th><strong>dU/dt</strong><br><strong>[kV/</strong>μ<strong>s]</strong></th></tr>
<tr><td>30</td><td>240</td><td>0,300</td><td>0,598</td><td>1,593</td></tr>
<tr><td>100</td><td>240</td><td>0,536</td><td>0,566</td><td>0,843</td></tr>
<tr><td>150</td><td>240</td><td>0,776</td><td>0,546</td><td>0,559</td></tr>
</table>
</div>

**Tableau 9.19 Variateur de fréquence, P45K, T2**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Longueur</strong><br><strong>de câble [m]</strong></th><th><strong>Tension</strong><br><strong>secteur [V]</strong></th><th><strong>Temps de montée</strong><br><strong>[</strong>μ<strong>s]</strong></th><th><strong>Vpic</strong><br><strong>[kV]</strong></th><th><strong>dU/dt</strong><br><strong>[kV/</strong>μ<strong>s]</strong></th></tr>
<tr><td>5</td><td>400</td><td>0,640</td><td>0,690</td><td>0,862</td></tr>
<tr><td>50</td><td>400</td><td>0,470</td><td>0,985</td><td>0,985</td></tr>
<tr><td>150</td><td>400</td><td>0,760</td><td>1,045</td><td>0,947</td></tr>
</table>
</div>

**Tableau 9.20 Variateur de fréquence, P1K5, T4**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Longueur</strong><br><strong>de câble [m]</strong></th><th><strong>Tension</strong><br><strong>secteur [V]</strong></th><th><strong>Temps de montée</strong><br><strong>[</strong>μ<strong>s]</strong></th><th><strong>Vpic</strong><br><strong>[kV]</strong></th><th><strong>dU/dt</strong><br><strong>[kV/</strong>μ<strong>s]</strong></th></tr>
<tr><td>5</td><td>400</td><td>0,172</td><td>0,890</td><td>4,156</td></tr>
<tr><td>50</td><td>400</td><td>0,310</td><td></td><td>2,564</td></tr>
<tr><td>150</td><td>400</td><td>0,370</td><td>1,190</td><td>1,770</td></tr>
</table>
</div>

**Tableau 9.21 Variateur de fréquence, P4K0, T4**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Longueur</strong><br><strong>de câble [m]</strong></th><th><strong>Tension</strong><br><strong>secteur [V]</strong></th><th><strong>Temps de montée</strong><br><strong>[</strong>μ<strong>s]</strong></th><th><strong>Vpic</strong><br><strong>[kV]</strong></th><th><strong>dU/dt</strong><br><strong>[kV/</strong>μ<strong>s]</strong></th></tr>
<tr><td>5</td><td>400</td><td>0,04755</td><td>0,739</td><td>8,035</td></tr>
<tr><td>50</td><td>400</td><td>0,207</td><td>1,040</td><td>4,548</td></tr>
<tr><td>150</td><td>400</td><td>0,6742</td><td>1,030</td><td>2,828</td></tr>
</table>
</div>

**Tableau 9.22 Variateur de fréquence, P7K5, T4**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Longueur</strong><br><strong>de câble [m]</strong></th><th><strong>Tension</strong><br><strong>secteur [V]</strong></th><th><strong>Temps de montée</strong><br><strong>[</strong>μ<strong>s]</strong></th><th><strong>Vpic</strong><br><strong>[kV]</strong></th><th><strong>dU/dt</strong><br><strong>[kV/</strong>μ<strong>s]</strong></th></tr>
<tr><td>15</td><td>400</td><td>0,408</td><td>0,718</td><td>1,402</td></tr>
<tr><td>100</td><td>400</td><td>0,364</td><td>1,050</td><td>2,376</td></tr>
<tr><td>150</td><td>400</td><td>0,400</td><td>0,980</td><td>2,000</td></tr>
</table>
</div>

**Tableau 9.23 Variateur de fréquence, P11K, T4**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Longueur</strong><br><strong>de câble [m]</strong></th><th><strong>Tension</strong><br><strong>secteur [V]</strong></th><th><strong>Temps de montée</strong><br><strong>[</strong>μ<strong>s]</strong></th><th><strong>Vpic</strong><br><strong>[kV]</strong></th><th><strong>dU/dt</strong><br><strong>[kV/</strong>μ<strong>s]</strong></th></tr>
<tr><td>36</td><td>400</td><td>0,422</td><td>1,060</td><td>2,014</td></tr>
<tr><td>100</td><td>400</td><td>0,464</td><td>0,900</td><td>1,616</td></tr>
<tr><td>150</td><td>400</td><td>0,896</td><td>1,000</td><td>0,915</td></tr>
</table>
</div>

**Tableau 9.24 Variateur de fréquence, P15K, T4**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Longueur</strong><br><strong>de câble [m]</strong></th><th><strong>Tension</strong><br><strong>secteur [V]</strong></th><th><strong>Temps de montée</strong><br><strong>[</strong>μ<strong>s]</strong></th><th><strong>Vpic</strong><br><strong>[kV]</strong></th><th><strong>dU/dt</strong><br><strong>[kV/</strong>μ<strong>s]</strong></th></tr>
<tr><td>36</td><td>400</td><td>0,344</td><td>1,040</td><td>2,442</td></tr>
<tr><td>100</td><td>400</td><td>1,000</td><td>1,190</td><td>0,950</td></tr>
<tr><td>150</td><td>400</td><td>1,400</td><td>1,040</td><td>0,596</td></tr>
</table>
</div>

<span id="page-186"></span>

## Spécifications générales et... Manuel de configuration

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Longueur</strong><br><strong>de câble [m]</strong></th><th><strong>Tension</strong><br><strong>secteur [V]</strong></th><th><strong>Temps de montée</strong><br><strong>[</strong>μ<strong>s]</strong></th><th><strong>Vpic</strong><br><strong>[kV]</strong></th><th><strong>dU/dt</strong><br><strong>[kV/</strong>μ<strong>s]</strong></th></tr>
<tr><td>36</td><td>400</td><td>0,232</td><td>0,950</td><td>3,534</td></tr>
<tr><td>100</td><td>400</td><td>0,410</td><td>0,980</td><td>1,927</td></tr>
<tr><td>150</td><td>400</td><td>0,430</td><td>0,970</td><td>1,860</td></tr>
</table>
</div>

**Tableau 9.26 Variateur de fréquence, P22K, T4**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Longueur</strong><br><strong>de câble [m]</strong></th><th><strong>Tension</strong><br><strong>secteur [V]</strong></th><th><strong>Temps de montée</strong><br><strong>[</strong>μ<strong>s]</strong></th><th><strong>Vpic</strong><br><strong>[kV]</strong></th><th><strong>dU/dt</strong><br><strong>[kV/</strong>μ<strong>s]</strong></th></tr>
<tr><td>15</td><td>400</td><td>0,271</td><td>1,000</td><td>3,100</td></tr>
<tr><td>100</td><td>400</td><td>0,440</td><td>1,000</td><td>1,818</td></tr>
<tr><td>150</td><td>400</td><td>0,520</td><td>0,990</td><td>1,510</td></tr>
</table>
</div>

**Tableau 9.27 Variateur de fréquence, P30K, T4**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Longueur</strong><br><strong>de câble [m]</strong></th><th><strong>Tension</strong><br><strong>secteur</strong></th><th><strong>Temps de montée</strong><br><strong>[</strong>μ<strong>s]</strong></th><th><strong>Vpic</strong><br><strong>[kV]</strong></th><th><strong>dU/dt</strong><br><strong>[kV/</strong>μ<strong>s]</strong></th></tr>
<tr><td>5</td><td>480</td><td>0,270</td><td>1,276</td><td>3,781</td></tr>
<tr><td>50</td><td>480</td><td>0,435</td><td>1,184</td><td>2,177</td></tr>
<tr><td>100</td><td>480</td><td>0,840</td><td>1,188</td><td>1,131</td></tr>
<tr><td>150</td><td>480</td><td>0,940</td><td>1,212</td><td>1,031</td></tr>
</table>
</div>

**Tableau 9.28 Variateur de fréquence, P37K, T4**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Longueur</strong><br><strong>de câble [m]</strong></th><th><strong>Tension</strong><br><strong>secteur [V]</strong></th><th><strong>Temps de montée</strong><br><strong>[</strong>μ<strong>s]</strong></th><th><strong>Vpic</strong><br><strong>[kV]</strong></th><th><strong>dU/dt</strong><br><strong>[kV/</strong>μ<strong>s]</strong></th></tr>
<tr><td>36</td><td>400</td><td>0,254</td><td>1,056</td><td>3,326</td></tr>
<tr><td>50</td><td>400</td><td>0,465</td><td>1,048</td><td>1,803</td></tr>
<tr><td>100</td><td>400</td><td>0,815</td><td>1,032</td><td>1,013</td></tr>
<tr><td>150</td><td>400</td><td>0,890</td><td>1,016</td><td>0,913</td></tr>
</table>
</div>

**Tableau 9.29 Variateur de fréquence, P45K, T4**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Longueur</strong><br><strong>de câble [m]</strong></th><th><strong>Tension</strong><br><strong>secteur [V]</strong></th><th><strong>Temps de montée</strong><br><strong>[</strong>μ<strong>s]</strong></th><th><strong>Vpic</strong><br><strong>[kV]</strong></th><th><strong>dU/dt</strong><br><strong>[kV/</strong>μ<strong>s]</strong></th></tr>
<tr><td>10</td><td>400</td><td>0,350</td><td>0,932</td><td>2,130</td></tr>
</table>
</div>

**Tableau 9.30 Variateur de fréquence, P55K, T4**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Longueur</strong><br><strong>de câble [m]</strong></th><th><strong>Tension</strong><br><strong>secteur [V]</strong></th><th><strong>Temps de montée</strong><br><strong>[</strong>μ<strong>s]</strong></th><th><strong>Vpic</strong><br><strong>[kV]</strong></th><th><strong>dU/dt</strong><br><strong>[kV/</strong>μ<strong>s]</strong></th></tr>
<tr><td>5</td><td>480</td><td>0,371</td><td>1,170</td><td>2,466</td></tr>
</table>
</div>

**Tableau 9.31 Variateur de fréquence, P75K, T4**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Longueur</strong><br><strong>de câble [m]</strong></th><th><strong>Tension</strong><br><strong>secteur [V]</strong></th><th><strong>Temps de montée</strong><br><strong>[</strong>μ<strong>s]</strong></th><th><strong>Vpic</strong><br><strong>[kV]</strong></th><th><strong>dU/dt</strong><br><strong>[kV/</strong>μ<strong>s]</strong></th></tr>
<tr><td>5</td><td>400</td><td>0,364</td><td>1,030</td><td>2,264</td></tr>
</table>
</div>

<span id="page-187"></span>
