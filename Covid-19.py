import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv('COVID_clinical_trials.csv')

# Basic exploration
print("Dataset shape:", df.shape)
print("\nFirst few rows:")
print(df.head())
print("\nColumns:", df.columns.tolist())
print("\nMissing values per column:")
print(df.isnull().sum())

# Data cleaning - fill missing values for key columns
df['Status'] = df['Status'].fillna('Unknown')
df['Phases'] = df['Phases'].fillna('Not Specified')
df['Study Type'] = df['Study Type'].fillna('Not Specified')

# Convert dates to datetime
date_cols = ['Start Date', 'Primary Completion Date', 'Completion Date', 'First Posted', 'Last Update Posted']
for col in date_cols:
    df[col] = pd.to_datetime(df[col], errors='coerce')

# Analysis 1: Status distribution
status_counts = df['Status'].value_counts()
plt.figure(figsize=(10, 6))
status_counts.plot(kind='bar')
plt.title('Distribution of Clinical Trial Status')
plt.xlabel('Status')
plt.ylabel('Number of Trials')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('trial_status_distribution.png')
plt.show()

# Analysis 2: Study types
study_type_counts = df['Study Type'].value_counts()
plt.figure(figsize=(10, 6))
study_type_counts.plot(kind='pie', autopct='%1.1f%%')
plt.title('Distribution of Study Types')
plt.ylabel('')
plt.tight_layout()
plt.savefig('study_type_distribution.png')
plt.show()

# Analysis 3: Phases distribution
phase_counts = df['Phases'].value_counts()
plt.figure(figsize=(12, 6))
phase_counts.plot(kind='barh')
plt.title('Distribution of Clinical Trial Phases')
plt.xlabel('Number of Trials')
plt.ylabel('Phase')
plt.tight_layout()
plt.savefig('trial_phases_distribution.png')
plt.show()

# Analysis 4: Sponsors/Collaborators
top_sponsors = df['Sponsor/Collaborators'].value_counts().head(15)
plt.figure(figsize=(12, 8))
top_sponsors.plot(kind='barh')
plt.title('Top 15 Sponsors/Collaborators')
plt.xlabel('Number of Trials')
plt.tight_layout()
plt.savefig('top_sponsors.png')
plt.show()

# Analysis 5: Enrollment trends
df['Enrollment'] = pd.to_numeric(df['Enrollment'], errors='coerce')
enrollment_stats = df['Enrollment'].describe()
print("\nEnrollment statistics:")
print(enrollment_stats)

# Filter out trials with extremely high enrollment (likely meta-studies)
reasonable_enrollment = df[df['Enrollment'] < 10000]
plt.figure(figsize=(10, 6))
sns.histplot(reasonable_enrollment['Enrollment'], bins=30, kde=True)
plt.title('Distribution of Enrollment Numbers (Excluding Extremes)')
plt.xlabel('Number of Participants')
plt.ylabel('Count')
plt.tight_layout()
plt.savefig('enrollment_distribution.png')
plt.show()

# Analysis 6: Timeline analysis
df['Year'] = df['Start Date'].dt.year
trials_by_year = df['Year'].value_counts().sort_index()
plt.figure(figsize=(10, 6))
trials_by_year.plot(kind='line', marker='o')
plt.title('Clinical Trials Started by Year')
plt.xlabel('Year')
plt.ylabel('Number of Trials')
plt.grid(True)
plt.tight_layout()
plt.savefig('trials_by_year.png')
plt.show()

# Analysis 7: Conditions studied
conditions = df['Conditions'].str.split('|', expand=True).stack().value_counts().head(20)
plt.figure(figsize=(12, 8))
conditions.plot(kind='barh')
plt.title('Top 20 Conditions Studied')
plt.xlabel('Number of Trials')
plt.tight_layout()
plt.savefig('top_conditions.png')
plt.show()

# Analysis 8: Interventions
interventions = df['Interventions'].str.split('|', expand=True).stack().value_counts().head(20)
plt.figure(figsize=(12, 8))
interventions.plot(kind='barh')
plt.title('Top 20 Interventions')
plt.xlabel('Number of Trials')
plt.tight_layout()
plt.savefig('top_interventions.png')
plt.show()

# Analysis 9: Study designs
designs = df['Study Designs'].str.split('|', expand=True).stack().value_counts().head(15)
plt.figure(figsize=(12, 8))
designs.plot(kind='barh')
plt.title('Top 15 Study Designs')
plt.xlabel('Number of Trials')
plt.tight_layout()
plt.savefig('study_designs.png')
plt.show()

# Save cleaned data to new CSV
df.to_csv('cleaned_COVID_clinical_trials.csv', index=False)

print("\nAnalysis complete. Visualizations saved as PNG files.")