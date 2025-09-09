import pandas as pd
import numpy as np
import random

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

def generate_realistic_customer_dataset(n_customers=200):
    """
    Generate a realistic customer dataset with exact column specifications
    """
    
    # Define categorical values exactly as specified
    education_levels = ['High School', 'College', 'Graduate', 'Post-Graduate', 'Doctorate']
    income_categories = ['Less than $40K', '$40K - $60K', '$60K - $80K', '$80K - $120K', '$120K +']
    card_categories = ['Blue', 'Silver', 'Gold', 'Platinum']
    
    # Define probability distributions for realistic data
    education_probs = [0.25, 0.35, 0.25, 0.12, 0.03]  # Most common: College, High School
    income_probs = [0.20, 0.25, 0.25, 0.20, 0.10]     # Normal distribution-like
    card_probs = [0.40, 0.30, 0.20, 0.10]             # Most common: Blue, Silver
    
    customers = []
    
    for i in range(n_customers):
        # Demographics
        age = np.random.randint(22, 75)
        dependent_count = np.random.choice([0, 1, 2, 3, 4], p=[0.30, 0.25, 0.25, 0.15, 0.05])
        
        # Account information
        months_on_book = np.random.randint(6, 60)
        education = np.random.choice(education_levels, p=education_probs)
        income = np.random.choice(income_categories, p=income_probs)
        card_category = np.random.choice(card_categories, p=card_probs)
        
        # Credit limit based on income and card type
        base_limit = {
            'Less than $40K': np.random.uniform(1000, 5000),
            '$40K - $60K': np.random.uniform(3000, 8000),
            '$60K - $80K': np.random.uniform(5000, 12000),
            '$80K - $120K': np.random.uniform(8000, 20000),
            '$120K +': np.random.uniform(12000, 30000)
        }
        
        card_multiplier = {
            'Blue': 1.0,
            'Silver': 1.2,
            'Gold': 1.5,
            'Platinum': 2.0
        }
        
        credit_limit = round(base_limit[income] * card_multiplier[card_category], 2)
        
        # Transaction behavior
        # Higher income and premium cards tend to have more transactions
        base_transactions = {
            'Blue': np.random.randint(5, 40),
            'Silver': np.random.randint(10, 50),
            'Gold': np.random.randint(15, 70),
            'Platinum': np.random.randint(20, 100)
        }
        
        total_trans_ct = base_transactions[card_category]
        
        # Transaction amounts based on income and card type
        income_multiplier = {
            'Less than $40K': 1.0,
            '$40K - $60K': 1.3,
            '$60K - $80K': 1.7,
            '$80K - $120K': 2.2,
            '$120K +': 3.0
        }
        
        avg_trans_amt = round(np.random.uniform(50, 200) * income_multiplier[income], 2)
        total_trans_amt = round(avg_trans_amt * total_trans_ct, 2)
        
        # Utilization ratio (more realistic distribution)
        if np.random.random() < 0.15:  # 15% very low utilization
            utilization = round(np.random.uniform(0, 10), 1)
        elif np.random.random() < 0.25:  # 25% high utilization
            utilization = round(np.random.uniform(70, 100), 1)
        else:  # 60% normal utilization
            utilization = round(np.random.uniform(10, 70), 1)
        
        # Customer service contacts
        contacts_count = np.random.choice([0, 1, 2, 3, 4, 5, 6], p=[0.30, 0.25, 0.20, 0.12, 0.08, 0.03, 0.02])
        
        # Inactive months
        months_inactive = np.random.choice([0, 1, 2, 3, 4], p=[0.50, 0.25, 0.15, 0.07, 0.03])
        
        # Churn logic - realistic factors
        churn_probability = 0.15  # Base churn rate
        
        # Risk factors that increase churn probability
        if months_inactive >= 3:
            churn_probability += 0.30
        elif months_inactive >= 2:
            churn_probability += 0.15
        
        if utilization < 5:  # Very low utilization
            churn_probability += 0.25
        elif utilization > 90:  # Very high utilization
            churn_probability += 0.20
        
        if contacts_count >= 4:  # High contact frequency
            churn_probability += 0.20
        
        if total_trans_ct < 10:  # Low transaction frequency
            churn_probability += 0.15
        
        if months_on_book < 12:  # New customers
            churn_probability += 0.10
        
        if age < 25:  # Young customers
            churn_probability += 0.05
        
        # Protective factors that decrease churn probability
        if card_category == 'Platinum':
            churn_probability -= 0.10
        elif card_category == 'Gold':
            churn_probability -= 0.05
        
        if dependent_count >= 2:
            churn_probability -= 0.05
        
        if months_on_book >= 36:  # Long-term customers
            churn_probability -= 0.08
        
        # Clip probability and determine churn
        churn_probability = max(0.02, min(0.70, churn_probability))
        attrition_flag = 1 if np.random.random() < churn_probability else 0
        
        # Create customer record
        customer = {
            'Customer_Age': age,
            'Dependent_count': dependent_count,
            'Months_on_book': months_on_book,
            'Education_Level': education,
            'Income_Category': income,
            'Card_Category': card_category,
            'Credit_Limit': credit_limit,
            'Avg_Utilization_Ratio': utilization,
            'Total_Trans_Amt': total_trans_amt,
            'Total_Trans_Ct': total_trans_ct,
            'Avg_Trans_Amt': avg_trans_amt,
            'Contacts_Count_12_mon': contacts_count,
            'Months_Inactive_12_mon': months_inactive,
            'Attrition_Flag': attrition_flag
        }
        
        customers.append(customer)
    
    return pd.DataFrame(customers)

# Generate the dataset
df = generate_realistic_customer_dataset(200)

# Display basic statistics
print("Dataset Overview:")
print(f"Total customers: {len(df)}")
print(f"Churn rate: {df['Attrition_Flag'].mean():.2%}")
print(f"\nColumn data types:")
print(df.dtypes)

print(f"\nCategorical value distributions:")
print(f"\nEducation Level:")
print(df['Education_Level'].value_counts())
print(f"\nIncome Category:")
print(df['Income_Category'].value_counts())
print(f"\nCard Category:")
print(df['Card_Category'].value_counts())

print(f"\nNumerical statistics:")
print(df.describe())

# Validate the dataset matches requirements
def validate_exact_requirements(df):
    """Validate dataset meets exact requirements"""
    required_columns = [
        'Attrition_Flag', 'Customer_Age', 'Dependent_count', 'Months_on_book',
        'Education_Level', 'Income_Category', 'Card_Category', 'Credit_Limit',
        'Avg_Utilization_Ratio', 'Total_Trans_Amt', 'Total_Trans_Ct',
        'Avg_Trans_Amt', 'Contacts_Count_12_mon', 'Months_Inactive_12_mon'
    ]
    
    education_values = ['High School', 'College', 'Graduate', 'Post-Graduate', 'Doctorate']
    income_values = ['Less than $40K', '$40K - $60K', '$60K - $80K', '$80K - $120K', '$120K +']
    card_values = ['Blue', 'Silver', 'Gold', 'Platinum']
    
    print("\n" + "="*60)
    print("DATASET VALIDATION REPORT")
    print("="*60)
    
    # Check columns
    missing_cols = [col for col in required_columns if col not in df.columns]
    if missing_cols:
        print(f"❌ Missing columns: {missing_cols}")
        return False
    else:
        print("✅ All required columns present")
    
    # Check categorical values
    invalid_education = df[~df['Education_Level'].isin(education_values)]['Education_Level'].unique()
    invalid_income = df[~df['Income_Category'].isin(income_values)]['Income_Category'].unique()
    invalid_card = df[~df['Card_Category'].isin(card_values)]['Card_Category'].unique()
    
    if len(invalid_education) > 0:
        print(f"❌ Invalid Education_Level values: {invalid_education}")
        return False
    else:
        print("✅ Education_Level values are valid")
    
    if len(invalid_income) > 0:
        print(f"❌ Invalid Income_Category values: {invalid_income}")
        return False
    else:
        print("✅ Income_Category values are valid")
    
    if len(invalid_card) > 0:
        print(f"❌ Invalid Card_Category values: {invalid_card}")
        return False
    else:
        print("✅ Card_Category values are valid")
    
    # Check target variable
    if not df['Attrition_Flag'].isin([0, 1]).all():
        print("❌ Attrition_Flag must be 0 or 1")
        return False
    else:
        print("✅ Attrition_Flag is binary (0/1)")
    
    # Check for missing values
    if df.isnull().any().any():
        print("❌ Dataset contains missing values")
        return False
    else:
        print("✅ No missing values")
    
    print("\n✅ DATASET VALIDATION PASSED - Ready for model training!")
    return True

# Validate the dataset
is_valid = validate_exact_requirements(df)

# Save to CSV
csv_filename = 'credit_card_customers_200.csv'
df.to_csv(csv_filename, index=False)

print(f"\n📁 Dataset saved as: {csv_filename}")
print(f"📊 Ready to use with the churn model!")

# Display first 10 rows
print(f"\nFirst 10 rows of the dataset:")
print(df.head(10).to_string())

# Show sample of how to load this data in the model
print(f"\n" + "="*60)
print("HOW TO USE THIS DATASET IN THE MODEL:")
print("="*60)
print("Replace this line in the churn model code:")
print("df = generate_sample_data(n_samples)")
print("\nWith:")
print(f"df = pd.read_csv('{csv_filename}')")
print("\nThen run the model normally!")