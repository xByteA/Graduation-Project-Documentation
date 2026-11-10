import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set global aesthetic style
plt.style.use('seaborn-v0_8-whitegrid')
plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['figure.dpi'] = 300
plt.rcParams['axes.titlesize'] = 14
plt.rcParams['axes.labelsize'] = 11
plt.rcParams['figure.autolayout'] = False

file_path = r"d:\Study\Programming\Projects\Grad_project_landing\Data visualization\dataset_11.csv"
output_dir = r"d:\Study\Programming\Projects\Grad_project_landing\Data visualization\output_plots"
os.makedirs(output_dir, exist_ok=True)

print("1. Loading dataset with index_col=False...")
df = pd.read_csv(file_path, sep=';', index_col=False)

# Clean column names
df.columns = [c.strip() for c in df.columns]

print("Dataset Shape:", df.shape)
print("Columns:", df.columns.tolist())

# Ensure numerical conversion for feature columns
num_cols = [c for c in df.columns if c != 'D_Hipotension']
for col in num_cols:
    df[col] = pd.to_numeric(df[col], errors='coerce')

# Calculate MAP (Mean Arterial Pressure) = TAD + (TAS - TAD)/3
df['D_MAP'] = df['D_TAD'] + (df['D_TAS'] - df['D_TAD']) / 3.0

# Print summary info
print("\nHypotension Distribution:")
print(df['D_Hipotension'].value_counts(dropna=False))

PALETTE = {'NO': '#1f77b4', 'SI': '#d62728'}
COLOR_NO = '#1f77b4'
COLOR_SI = '#d62728'

# ---------------------------------------------------------
# Figure 1: Demographics & Hypotension Prevalence
# ---------------------------------------------------------
fig, axes = plt.subplots(1, 3, figsize=(18, 5.5))
fig.suptitle('Hemodialysis Dataset: Demographics & Intradialytic Hypotension Prevalence', 
             fontsize=16, fontweight='bold', y=1.03)

# 1A. Target Distribution Bar Chart
hypo_counts = df['D_Hipotension'].value_counts()
bars = axes[0].bar(hypo_counts.index, hypo_counts.values, color=[PALETTE[x] for x in hypo_counts.index], edgecolor='black', width=0.5)
axes[0].set_title('Intradialytic Hypotension Count', fontweight='bold')
axes[0].set_xlabel('Hypotension Occurrence (NO = No, SI = Yes)')
axes[0].set_ylabel('Number of Hemodialysis Sessions')
axes[0].set_ylim(0, max(hypo_counts.values) * 1.15)
for bar in bars:
    yval = bar.get_height()
    pct = (yval / len(df)) * 100
    axes[0].text(bar.get_x() + bar.get_width()/2.0, yval + 150, f'{yval:,}\n({pct:.1f}%)', 
                 ha='center', va='bottom', fontweight='bold', fontsize=11)

# 1B. Age Distribution by Hypotension Status
sns.histplot(data=df, x='D_Edad', hue='D_Hipotension', kde=True, ax=axes[1], 
             palette=PALETTE, element='step', common_norm=False)
axes[1].set_title('Patient Age Distribution by Hypotension Status', fontweight='bold')
axes[1].set_xlabel('Age (Years)')
axes[1].set_ylabel('Density / Count')

# 1C. Gender Breakdown vs Hypotension Rate
df_sex = df.copy()
df_sex['Gender'] = df_sex['D_Sexo'].map({1: 'Male (1)', 2: 'Female (2)'})
sex_ct = pd.crosstab(df_sex['Gender'], df_sex['D_Hipotension'], normalize='index') * 100
sex_ct.plot(kind='bar', stacked=True, ax=axes[2], color=['#1f77b4', '#d62728'], edgecolor='black')
axes[2].set_title('Hypotension Proportion by Gender (%)', fontweight='bold')
axes[2].set_xlabel('Gender')
axes[2].set_ylabel('Percentage (%)')
axes[2].legend(title='Hypotension', loc='upper right')
axes[2].set_xticklabels(axes[2].get_xticklabels(), rotation=0)
for p in axes[2].patches:
    width, height = p.get_width(), p.get_height()
    if height > 5:
        x, y = p.get_xy() 
        axes[2].text(x + width/2, y + height/2, f'{height:.1f}%', ha='center', va='center', color='white', fontweight='bold')

plt.tight_layout()
fig1_path = os.path.join(output_dir, '01_demographics_overview.png')
plt.savefig(fig1_path, bbox_inches='tight', dpi=300)
plt.close()
print(f"Saved {fig1_path}")

# ---------------------------------------------------------
# Figure 2: Hemodynamics & Vital Signs
# ---------------------------------------------------------
fig, axes = plt.subplots(2, 2, figsize=(15, 11))
fig.suptitle('Hemodynamic Monitoring & Vital Signs (TAS, TAD, MAP, Pulse)', fontsize=16, fontweight='bold', y=0.98)

# 2A. Systolic Blood Pressure (D_TAS) Boxplot
sns.boxplot(data=df, x='D_Hipotension', y='D_TAS', ax=axes[0, 0], palette=PALETTE, hue='D_Hipotension', legend=False)
axes[0, 0].set_title('Systolic Blood Pressure (D_TAS, mmHg)', fontweight='bold')
axes[0, 0].set_ylabel('Systolic BP (mmHg)')
axes[0, 0].axhline(90, color='red', linestyle='--', label='Hypotension Threshold (90 mmHg)')
axes[0, 0].legend()

# 2B. Diastolic Blood Pressure (D_TAD) Boxplot
sns.boxplot(data=df, x='D_Hipotension', y='D_TAD', ax=axes[0, 1], palette=PALETTE, hue='D_Hipotension', legend=False)
axes[0, 1].set_title('Diastolic Blood Pressure (D_TAD, mmHg)', fontweight='bold')
axes[0, 1].set_ylabel('Diastolic BP (mmHg)')

# 2C. Mean Arterial Pressure (D_MAP) KDE
sns.kdeplot(data=df, x='D_MAP', hue='D_Hipotension', palette=PALETTE, ax=axes[1, 0], fill=True, alpha=0.3)
axes[1, 0].set_title('Mean Arterial Pressure (MAP, mmHg) Distribution', fontweight='bold')
axes[1, 0].set_xlabel('MAP (mmHg)')

# 2D. Pulse Rate (D_Pulso) Boxplot
sns.boxplot(data=df, x='D_Hipotension', y='D_Pulso', ax=axes[1, 1], palette=PALETTE, hue='D_Hipotension', legend=False)
axes[1, 1].set_title('Heart Pulse Rate (D_Pulso, bpm)', fontweight='bold')
axes[1, 1].set_ylabel('Pulse (bpm)')

plt.tight_layout()
fig2_path = os.path.join(output_dir, '02_hemodynamics_vitals.png')
plt.savefig(fig2_path, bbox_inches='tight', dpi=300)
plt.close()
print(f"Saved {fig2_path}")

# ---------------------------------------------------------
# Figure 3: Weight Dynamics & Ultrafiltration (UF)
# ---------------------------------------------------------
fig, axes = plt.subplots(2, 2, figsize=(15, 11))
fig.suptitle('Fluid Balance, Weight Dynamics & Dialysis Adequacy', fontsize=16, fontweight='bold', y=0.98)

# 3A. Weight Gain (D_Ganancia)
sns.violinplot(data=df, x='D_Hipotension', y='D_Ganancia', ax=axes[0, 0], palette=PALETTE, hue='D_Hipotension', legend=False, inner='quartile')
axes[0, 0].set_title('Interdialytic Weight Gain (D_Ganancia, kg)', fontweight='bold')
axes[0, 0].set_ylabel('Weight Gain (kg)')

# 3B. Ultrafiltration Rate (D_UF)
sns.boxplot(data=df, x='D_Hipotension', y='D_UF', ax=axes[0, 1], palette=PALETTE, hue='D_Hipotension', legend=False)
axes[0, 1].set_title('Ultrafiltration Rate (D_UF, L)', fontweight='bold')
axes[0, 1].set_ylabel('Ultrafiltration Volume (L)')

# 3C. Dialytic Adequacy (D_Kt)
sns.kdeplot(data=df, x='D_Kt', hue='D_Hipotension', palette=PALETTE, ax=axes[1, 0], fill=True, alpha=0.3)
axes[1, 0].set_title('Dialysis Dose / Adequacy (D_Kt)', fontweight='bold')
axes[1, 0].set_xlabel('Kt Value')

# 3D. Pre- vs Post-Dialysis Weight Shift
df_w = df.melt(id_vars=['D_Hipotension'], value_vars=['D_PesoPre', 'D_PesoPost'], var_name='Timing', value_name='Weight')
df_w['Timing'] = df_w['Timing'].map({'D_PesoPre': 'Pre-Dialysis', 'D_PesoPost': 'Post-Dialysis'})
sns.boxplot(data=df_w, x='Timing', y='Weight', hue='D_Hipotension', ax=axes[1, 1], palette=PALETTE)
axes[1, 1].set_title('Patient Weight Comparison (Pre vs Post Dialysis)', fontweight='bold')
axes[1, 1].set_ylabel('Weight (kg)')

plt.tight_layout()
fig3_path = os.path.join(output_dir, '03_weight_and_ultrafiltration.png')
plt.savefig(fig3_path, bbox_inches='tight', dpi=300)
plt.close()
print(f"Saved {fig3_path}")

# ---------------------------------------------------------
# Figure 4: Machine Operational Settings & Circuit Pressures
# ---------------------------------------------------------
fig, axes = plt.subplots(2, 2, figsize=(15, 11))
fig.suptitle('Dialysis Machine Parameters & Vascular Access Pressures', fontsize=16, fontweight='bold', y=0.98)

# 4A. Blood Flow Rate (D_FlujoSangre)
sns.boxplot(data=df, x='D_Hipotension', y='D_FlujoSangre', ax=axes[0, 0], palette=PALETTE, hue='D_Hipotension', legend=False)
axes[0, 0].set_title('Blood Flow Rate (D_FlujoSangre, mL/min)', fontweight='bold')
axes[0, 0].set_ylabel('Blood Flow (mL/min)')

# 4B. Arterial Circuit Pressure (D_PresionArterial)
sns.boxplot(data=df, x='D_Hipotension', y='D_PresionArterial', ax=axes[0, 1], palette=PALETTE, hue='D_Hipotension', legend=False)
axes[0, 1].set_title('Arterial Pressure (D_PresionArterial, mmHg)', fontweight='bold')
axes[0, 1].set_ylabel('Arterial Pressure (mmHg)')

# 4C. Venous Circuit Pressure (D_PresionVenosa)
sns.boxplot(data=df, x='D_Hipotension', y='D_PresionVenosa', ax=axes[1, 0], palette=PALETTE, hue='D_Hipotension', legend=False)
axes[1, 0].set_title('Venous Pressure (D_PresionVenosa, mmHg)', fontweight='bold')
axes[1, 0].set_ylabel('Venous Pressure (mmHg)')

# 4D. Transmembrane Pressure (D_PTM)
sns.boxplot(data=df, x='D_Hipotension', y='D_PTM', ax=axes[1, 1], palette=PALETTE, hue='D_Hipotension', legend=False)
axes[1, 1].set_title('Transmembrane Pressure (D_PTM, mmHg)', fontweight='bold')
axes[1, 1].set_ylabel('PTM (mmHg)')

plt.tight_layout()
fig4_path = os.path.join(output_dir, '04_machine_pressures.png')
plt.savefig(fig4_path, bbox_inches='tight', dpi=300)
plt.close()
print(f"Saved {fig4_path}")

# ---------------------------------------------------------
# Figure 5: Feature Correlation Matrix Heatmap
# ---------------------------------------------------------
plt.figure(figsize=(16, 12))
numeric_df = df.select_dtypes(include=[np.number]).copy()
numeric_df['Target_Hypotension_SI'] = (df['D_Hipotension'] == 'SI').astype(int)

corr = numeric_df.corr()
mask = np.triu(np.ones_like(corr, dtype=bool))

sns.heatmap(corr, mask=mask, annot=True, fmt='.2f', cmap='coolwarm', 
            vmin=-1, vmax=1, center=0, square=True, linewidths=.5, cbar_kws={"shrink": .8},
            annot_kws={"size": 7.5})
plt.title('Clinical & Dialysis Parameters Correlation Heatmap', fontsize=16, fontweight='bold', pad=20)
plt.xticks(rotation=45, ha='right', fontsize=9.5)
plt.yticks(fontsize=9.5)

fig5_path = os.path.join(output_dir, '05_correlation_heatmap.png')
plt.savefig(fig5_path, bbox_inches='tight', dpi=300)
plt.close()
print(f"Saved {fig5_path}")

# ---------------------------------------------------------
# Figure 6: Feature Effect Sizes (Cohen's d)
# ---------------------------------------------------------
plt.figure(figsize=(12, 7.5))

df_si = numeric_df[numeric_df['Target_Hypotension_SI'] == 1]
df_no = numeric_df[numeric_df['Target_Hypotension_SI'] == 0]

cohen_dict = {}
for col in numeric_df.columns:
    if col == 'Target_Hypotension_SI':
        continue
    m_si, m_no = df_si[col].mean(), df_no[col].mean()
    s_si, s_no = df_si[col].std(), df_no[col].std()
    s_pooled = np.sqrt(((s_si**2) + (s_no**2)) / 2.0)
    if s_pooled > 0:
        cohen_dict[col] = (m_si - m_no) / s_pooled

effect_df = pd.DataFrame(list(cohen_dict.items()), columns=['Feature', 'Effect_Size']).sort_values('Effect_Size')

bar_colors = ['#d62728' if x < 0 else '#1f77b4' for x in effect_df['Effect_Size']]
bars = plt.barh(effect_df['Feature'], effect_df['Effect_Size'], color=bar_colors, edgecolor='black', height=0.7)
plt.axvline(0, color='black', linestyle='--', linewidth=1.2)
plt.title("Standardized Feature Effect Sizes (Cohen's d: Hypotension SI vs NO)", fontsize=14, fontweight='bold', pad=15)
plt.xlabel("Effect Size (Cohen's d)\n[Negative = Lower in Hypotension (Red) | Positive = Higher in Hypotension (Blue)]", fontsize=11)
plt.grid(axis='x', linestyle=':', alpha=0.7)

for bar in bars:
    val = bar.get_width()
    offset = 0.02 if val >= 0 else -0.02
    ha = 'left' if val >= 0 else 'right'
    plt.text(val + offset, bar.get_y() + bar.get_height()/2.0, f'{val:.2f}', ha=ha, va='center', fontsize=9, fontweight='bold')

plt.tight_layout()
fig6_path = os.path.join(output_dir, '06_feature_effect_sizes.png')
plt.savefig(fig6_path, bbox_inches='tight', dpi=300)
plt.close()
print(f"Saved {fig6_path}")

# ---------------------------------------------------------
# Figure 7: Systolic vs Diastolic Blood Pressure Joint Distribution
# ---------------------------------------------------------
g = sns.jointplot(data=df.sample(min(4000, len(df)), random_state=42), 
                  x='D_TAD', y='D_TAS', hue='D_Hipotension', palette=PALETTE,
                  kind='kde', fill=True, alpha=0.4, height=8.5)
g.fig.suptitle('Joint Probability Density: Systolic (TAS) vs Diastolic (TAD) BP', fontweight='bold', y=1.02)
g.set_axis_labels('Diastolic BP (D_TAD, mmHg)', 'Systolic BP (D_TAS, mmHg)', fontsize=11, fontweight='bold')

fig7_path = os.path.join(output_dir, '07_bp_joint_density.png')
g.savefig(fig7_path, bbox_inches='tight', dpi=300)
plt.close()
print(f"Saved {fig7_path}")

# ---------------------------------------------------------
# Export Detailed Statistical Table
# ---------------------------------------------------------
stats_df = df.groupby('D_Hipotension')[['D_TAS', 'D_TAD', 'D_MAP', 'D_Pulso', 'D_UF', 'D_Ganancia', 'D_Edad', 'D_FlujoSangre', 'D_PTM', 'D_Kt']].agg(
    ['mean', 'std', 'median', lambda x: np.percentile(x.dropna(), 75) - np.percentile(x.dropna(), 25)]
)
stats_df.columns = ['_'.join(c) for c in stats_df.columns]
stats_path = os.path.join(output_dir, 'clinical_summary_statistics.csv')
stats_df.round(2).to_csv(stats_path)
print(f"Saved statistics table to {stats_path}")

print("\nSUCCESS: All 7 visual figures and statistics exported successfully!")
