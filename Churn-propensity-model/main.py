import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score, roc_curve
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# Generate sample credit card data
np.random.seed(42)
n_samples = 5000

df = pd.read_csv(r'C:\Users\shivt\OneDrive\Desktop\Churn-propensity-model\credit_card_customers_200.csv')

# Customer demographics
age = np.random.normal(45, 15, n_samples).astype(int)
age = np.clip(age, 18, 80)

# Account information
months_on_book = np.random.gamma(2, 12, n_samples).astype(int)
months_on_book = np.clip(months_on_book, 1, 60)

# Financial behavior
credit_limit = np.random.lognormal(8.5, 0.8, n_samples)
credit_limit = np.round(credit_limit, 2)

# Create correlation between usage and limit
utilization_ratio = np.random.beta(2, 5, n_samples)
avg_utilization = utilization_ratio * 100

# Transaction behavior
total_trans_amt = np.random.gamma(3, 1000, n_samples)
total_trans_ct = np.random.poisson(20, n_samples) + 1

# Average transaction amount
avg_trans_amt = total_trans_amt / total_trans_ct

# Contacts and complaints
contacts_count = np.random.poisson(2, n_samples)
months_inactive = np.random.poisson(1, n_samples)

# Relationship variables
dependent_count = np.random.poisson(1.5, n_samples)
dependent_count = np.clip(dependent_count, 0, 5)

# Education and income (categorical)
education_levels = ['High School', 'College', 'Graduate', 'Post-Graduate', 'Doctorate']
education = np.random.choice(education_levels, n_samples, p=[0.3, 0.35, 0.2, 0.1, 0.05])

income_categories = ['Less than $40K', '$40K - $60K', '$60K - $80K', '$80K - $120K', '$120K +']
income = np.random.choice(income_categories, n_samples, p=[0.25, 0.25, 0.25, 0.15, 0.1])

# Card category
card_categories = ['Blue', 'Silver', 'Gold', 'Platinum']
card_category = np.random.choice(card_categories, n_samples, p=[0.4, 0.3, 0.2, 0.1])

# Create churn logic based on realistic factors
churn_prob = (
    0.1 +  # Base churn rate
    0.3 * (months_inactive > 2) +  # Inactive customers more likely to churn
    0.2 * (avg_utilization < 10) +  # Low utilization
    0.15 * (contacts_count > 4) +  # High contact frequency
    0.1 * (total_trans_ct < 10) +  # Low transaction frequency
    0.1 * (months_on_book < 12) +  # New customers
    -0.05 * (card_category == 'Platinum') +  # Premium customers less likely to churn
    -0.03 * (dependent_count > 2)  # Customers with dependents less likely to churn
)

# Add some noise and clip probabilities
churn_prob += np.random.normal(0, 0.05, n_samples)
churn_prob = np.clip(churn_prob, 0.05, 0.8)

# Generate churn labels
churn = np.random.binomial(1, churn_prob, n_samples)

# Create DataFrame
data = pd.DataFrame({
    'Customer_Age': age,
    'Dependent_count': dependent_count,
    'Months_on_book': months_on_book,
    'Education_Level': education,
    'Income_Category': income,
    'Card_Category': card_category,
    'Credit_Limit': credit_limit,
    'Avg_Utilization_Ratio': avg_utilization,
    'Total_Trans_Amt': total_trans_amt,
    'Total_Trans_Ct': total_trans_ct,
    'Avg_Trans_Amt': avg_trans_amt,
    'Contacts_Count_12_mon': contacts_count,
    'Months_Inactive_12_mon': months_inactive,
    'Attrition_Flag': churn
})

# return data  # Remove or comment out if not inside a function

# Option 1: Use your own dataset
# Uncomment and modify the following lines to load your dataset:
# df = pd.read_csv('your_dataset.csv')  # Replace with your file path
# df = pd.read_excel('your_dataset.xlsx')  # For Excel files

# Option 2: Use generated sample data (for testing)

df = pd.read_csv(r'C:\Users\shivt\OneDrive\Desktop\Churn-propensity-model\credit_card_customers_200.csv')

print("Dataset Overview:")
print(f"Dataset shape: {df.shape}")
print(f"Churn rate: {df['Attrition_Flag'].mean():.2%}")
print("\nFirst few rows:")
print(df.head())

"""
REQUIRED DATASET PARAMETERS FOR CHURN MODEL
===========================================

Your dataset must contain the following columns with these exact names:

MANDATORY COLUMNS:
1. 'Attrition_Flag' - Target variable (0 = No Churn, 1 = Churn)

REQUIRED FEATURE COLUMNS:
2. 'Customer_Age' - Customer age in years (integer)
3. 'Dependent_count' - Number of dependents (integer, 0-5)
4. 'Months_on_book' - Account tenure in months (integer)
5. 'Education_Level' - Education level (categorical: 'High School', 'College', 'Graduate', 'Post-Graduate', 'Doctorate')
6. 'Income_Category' - Income bracket (categorical: 'Less than $40K', '$40K - $60K', '$60K - $80K', '$80K - $120K', '$120K +')
7. 'Card_Category' - Card type (categorical: 'Blue', 'Silver', 'Gold', 'Platinum')
8. 'Credit_Limit' - Credit limit amount (float)
9. 'Avg_Utilization_Ratio' - Average utilization percentage (float, 0-100)
10. 'Total_Trans_Amt' - Total transaction amount (float)
11. 'Total_Trans_Ct' - Total transaction count (integer)
12. 'Avg_Trans_Amt' - Average transaction amount (float)
13. 'Contacts_Count_12_mon' - Number of contacts in 12 months (integer)
14. 'Months_Inactive_12_mon' - Months inactive in 12 months (integer)

DATA REQUIREMENTS:
- No missing values in mandatory columns
- Categorical columns must use exact string values shown above
- Numerical columns should be properly formatted (no text, special characters)
- Target variable must be binary (0/1)
- Minimum 1000 rows recommended for stable model performance

EXAMPLE CSV FORMAT:
Customer_Age,Dependent_count,Months_on_book,Education_Level,Income_Category,Card_Category,Credit_Limit,Avg_Utilization_Ratio,Total_Trans_Amt,Total_Trans_Ct,Avg_Trans_Amt,Contacts_Count_12_mon,Months_Inactive_12_mon,Attrition_Flag
45,2,36,College,$60K - $80K,Gold,12691.51,17.5,4404.09,65,67.75,3,1,0
35,3,36,Graduate,$80K - $120K,Gold,8256.96,15.2,1665.89,39,42.71,2,1,0
...

TO USE YOUR DATASET:
1. Ensure your CSV/Excel file has all required columns
2. Replace the file path in the code: df = pd.read_csv('your_file.csv')
3. Run the data validation function below to check compatibility
"""

def validate_dataset(df):
    """Validate that the dataset has all required columns and proper format"""
    
    required_columns = [
        'Customer_Age', 'Dependent_count', 'Months_on_book', 'Education_Level',
        'Income_Category', 'Card_Category', 'Credit_Limit', 'Avg_Utilization_Ratio',
        'Total_Trans_Amt', 'Total_Trans_Ct', 'Avg_Trans_Amt', 'Contacts_Count_12_mon',
        'Months_Inactive_12_mon', 'Attrition_Flag'
    ]
    
    categorical_expected = {
        'Education_Level': ['High School', 'College', 'Graduate', 'Post-Graduate', 'Doctorate'],
        'Income_Category': ['Less than $40K', '$40K - $60K', '$60K - $80K', '$80K - $120K', '$120K +'],
        'Card_Category': ['Blue', 'Silver', 'Gold', 'Platinum']
    }
    
    print("DATASET VALIDATION REPORT")
    print("=" * 50)
    
    # Check required columns
    missing_cols = [col for col in required_columns if col not in df.columns]
    if missing_cols:
        print(f"❌ MISSING COLUMNS: {missing_cols}")
        return False
    else:
        print("✅ All required columns present")
    
    # Check data types and ranges
    validation_passed = True
    
    # Check target variable
    if not df['Attrition_Flag'].isin([0, 1]).all():
        print("❌ Attrition_Flag must contain only 0 (no churn) and 1 (churn)")
        validation_passed = False
    else:
        churn_rate = df['Attrition_Flag'].mean()
        print(f"✅ Target variable valid. Churn rate: {churn_rate:.2%}")
    
    # Check categorical columns
    for col, expected_values in categorical_expected.items():
        unique_values = df[col].unique()
        unexpected_values = [val for val in unique_values if val not in expected_values]
        if unexpected_values:
            print(f"❌ {col} contains unexpected values: {unexpected_values}")
            print(f"   Expected values: {expected_values}")
            validation_passed = False
        else:
            print(f"✅ {col} values are valid")
    
    # Check for missing values
    missing_data = df[required_columns].isnull().sum()
    if missing_data.any():
        print(f"❌ Missing values found:")
        for col, missing_count in missing_data[missing_data > 0].items():
            print(f"   {col}: {missing_count} missing values")
        validation_passed = False
    else:
        print("✅ No missing values found")
    
    # Check numerical ranges
    if (df['Customer_Age'] < 18).any() or (df['Customer_Age'] > 100).any():
        print("⚠️  Warning: Customer_Age contains values outside typical range (18-100)")
    
    if (df['Avg_Utilization_Ratio'] < 0).any() or (df['Avg_Utilization_Ratio'] > 100).any():
        print("⚠️  Warning: Avg_Utilization_Ratio should be between 0-100")
    
    if (df['Credit_Limit'] <= 0).any():
        print("⚠️  Warning: Credit_Limit contains zero or negative values")
    
    print(f"\nDataset shape: {df.shape}")
    print(f"Recommended minimum: 1000 rows")
    
    if validation_passed:
        print("\n✅ DATASET VALIDATION PASSED - Ready for model training!")
        return True
    else:
        print("\n❌ DATASET VALIDATION FAILED - Please fix the issues above")
        return False

# Alternative: Create a flexible preprocessor for different column names
class FlexibleChurnPreprocessor:
    """
    Flexible preprocessor that can handle different column names
    Use this if your dataset has different column names
    """
    def __init__(self, column_mapping=None):
        self.column_mapping = column_mapping or {}
        self.label_encoders = {}
        self.scaler = StandardScaler()
        
    def set_column_mapping(self, mapping):
        """
        Set custom column mapping for your dataset
        
        Example:
        mapping = {
            'age': 'Customer_Age',
            'tenure_months': 'Months_on_book',
            'churn_flag': 'Attrition_Flag',
            # ... other mappings
        }
        """
        self.column_mapping = mapping
        
    def fit_transform(self, df):
        """Fit preprocessor and transform data with flexible column names"""
        df_processed = df.copy()
        
        # Apply column mapping if provided
        if self.column_mapping:
            df_processed = df_processed.rename(columns=self.column_mapping)
        
        # Continue with standard preprocessing...
        categorical_cols = ['Education_Level', 'Income_Category', 'Card_Category']
        for col in categorical_cols:
            if col in df_processed.columns:
                le = LabelEncoder()
                df_processed[col] = le.fit_transform(df_processed[col])
                self.label_encoders[col] = le
        
        # Feature engineering
        if 'Avg_Utilization_Ratio' in df_processed.columns:
            df_processed['Credit_Utilization_Ratio'] = df_processed['Avg_Utilization_Ratio'] / 100
        
        if all(col in df_processed.columns for col in ['Total_Trans_Amt', 'Total_Trans_Ct']):
            df_processed['Trans_Amt_per_Trans'] = df_processed['Total_Trans_Amt'] / df_processed['Total_Trans_Ct']
        
        if all(col in df_processed.columns for col in ['Total_Trans_Amt', 'Credit_Limit']):
            df_processed['Credit_Usage_Ratio'] = df_processed['Total_Trans_Amt'] / df_processed['Credit_Limit']
        
        # Separate features and target
        target_col = 'Attrition_Flag'
        if target_col in df_processed.columns:
            X = df_processed.drop(target_col, axis=1)
            y = df_processed[target_col]
        else:
            X = df_processed
            y = None
        
        # Scale numerical features
        X_scaled = pd.DataFrame(
            self.scaler.fit_transform(X),
            columns=X.columns,
            index=X.index
        )
        
        if y is not None:
            return X_scaled, y
        else:
            return X_scaled
class ChurnPreprocessor:
    def __init__(self):
        self.label_encoders = {}
        self.scaler = StandardScaler()
        
    def fit_transform(self, df):
        """Fit preprocessor and transform data"""
        df_processed = df.copy()
        
        # Encode categorical variables
        categorical_cols = ['Education_Level', 'Income_Category', 'Card_Category']
        for col in categorical_cols:
            le = LabelEncoder()
            df_processed[col] = le.fit_transform(df_processed[col])
            self.label_encoders[col] = le
        
        # Feature engineering
        df_processed['Credit_Utilization_Ratio'] = df_processed['Avg_Utilization_Ratio'] / 100
        df_processed['Trans_Amt_per_Trans'] = df_processed['Total_Trans_Amt'] / df_processed['Total_Trans_Ct']
        df_processed['Credit_Usage_Ratio'] = df_processed['Total_Trans_Amt'] / df_processed['Credit_Limit']
        
        # Separate features and target
        X = df_processed.drop('Attrition_Flag', axis=1)
        y = df_processed['Attrition_Flag']
        
        # Scale numerical features
        X_scaled = pd.DataFrame(
            self.scaler.fit_transform(X),
            columns=X.columns,
            index=X.index
        )
        
        return X_scaled, y
    
    def transform(self, df):
        """Transform new data using fitted preprocessor"""
        df_processed = df.copy()
        
        # Apply label encoders
        for col, le in self.label_encoders.items():
            df_processed[col] = le.transform(df_processed[col])
        
        # Feature engineering
        df_processed['Credit_Utilization_Ratio'] = df_processed['Avg_Utilization_Ratio'] / 100
        df_processed['Trans_Amt_per_Trans'] = df_processed['Total_Trans_Amt'] / df_processed['Total_Trans_Ct']
        df_processed['Credit_Usage_Ratio'] = df_processed['Total_Trans_Amt'] / df_processed['Credit_Limit']
        
        # Remove target if present
        if 'Attrition_Flag' in df_processed.columns:
            df_processed = df_processed.drop('Attrition_Flag', axis=1)
        
        # Scale features
        X_scaled = pd.DataFrame(
            self.scaler.transform(df_processed),
            columns=df_processed.columns,
            index=df_processed.index
        )
        
        return X_scaled

# Preprocess the data
preprocessor = ChurnPreprocessor()
X, y = preprocessor.fit_transform(df)

# Split the data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

print(f"\nTraining set shape: {X_train.shape}")
print(f"Test set shape: {X_test.shape}")
print(f"Training set churn rate: {y_train.mean():.2%}")
print(f"Test set churn rate: {y_test.mean():.2%}")

# Model Training
class ChurnModel:
    def __init__(self):
        self.models = {
            'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),
            'Logistic Regression': LogisticRegression(random_state=42, max_iter=1000)
        }
        self.best_model = None
        self.best_score = 0
        
    def train_models(self, X_train, y_train):
        """Train multiple models and select the best one"""
        results = {}
        
        for name, model in self.models.items():
            # Train model
            model.fit(X_train, y_train)
            
            # Evaluate on training set
            train_score = roc_auc_score(y_train, model.predict_proba(X_train)[:, 1])
            results[name] = {
                'model': model,
                'train_auc': train_score
            }
            
            print(f"{name} - Training AUC: {train_score:.4f}")
        
        # Select best model based on training AUC
        best_name = max(results.keys(), key=lambda x: results[x]['train_auc'])
        self.best_model = results[best_name]['model']
        self.best_score = results[best_name]['train_auc']
        
        print(f"\nBest model: {best_name}")
        return results
    
    def evaluate(self, X_test, y_test):
        """Evaluate the best model on test set"""
        if self.best_model is None:
            raise ValueError("No model trained yet!")
        
        # Predictions
        y_pred = self.best_model.predict(X_test)
        y_pred_proba = self.best_model.predict_proba(X_test)[:, 1]
        
        # Metrics
        auc_score = roc_auc_score(y_test, y_pred_proba)
        
        print(f"\nTest Set Evaluation:")
        print(f"AUC Score: {auc_score:.4f}")
        print("\nClassification Report:")
        print(classification_report(y_test, y_pred))
        
        return {
            'auc_score': auc_score,
            'y_pred': y_pred,
            'y_pred_proba': y_pred_proba
        }
    
    def get_feature_importance(self, feature_names):
        """Get feature importance from the best model"""
        if hasattr(self.best_model, 'feature_importances_'):
            importance_df = pd.DataFrame({
                'feature': feature_names,
                'importance': self.best_model.feature_importances_
            }).sort_values('importance', ascending=False)
            return importance_df
        else:
            # For logistic regression, use coefficients
            importance_df = pd.DataFrame({
                'feature': feature_names,
                'importance': abs(self.best_model.coef_[0])
            }).sort_values('importance', ascending=False)
            return importance_df

# Train the models
churn_model = ChurnModel()
training_results = churn_model.train_models(X_train, y_train)

# Evaluate on test set
test_results = churn_model.evaluate(X_test, y_test)

# Feature importance
feature_importance = churn_model.get_feature_importance(X.columns)
print("\nTop 10 Most Important Features:")
print(feature_importance.head(10))

# Visualization functions
def plot_feature_importance(importance_df, top_n=10):
    """Plot feature importance"""
    plt.figure(figsize=(10, 6))
    top_features = importance_df.head(top_n)
    plt.barh(range(len(top_features)), top_features['importance'])
    plt.yticks(range(len(top_features)), top_features['feature'])
    plt.xlabel('Importance')
    plt.title(f'Top {top_n} Feature Importance for Churn Prediction')
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.show()

def plot_roc_curve(y_test, y_pred_proba):
    """Plot ROC curve"""
    fpr, tpr, _ = roc_curve(y_test, y_pred_proba)
    auc_score = roc_auc_score(y_test, y_pred_proba)
    
    plt.figure(figsize=(8, 6))
    plt.plot(fpr, tpr, label=f'ROC Curve (AUC = {auc_score:.4f})')
    plt.plot([0, 1], [0, 1], 'k--', label='Random Classifier')
    plt.xlabel('False Positive Rate')
    plt.ylabel('True Positive Rate')
    plt.title('ROC Curve - Churn Prediction')
    plt.legend()
    plt.grid(True)
    plt.show()

# Create visualizations
plot_feature_importance(feature_importance)
plot_roc_curve(y_test, test_results['y_pred_proba'])

# Prediction function for new customers
def predict_churn(customer_data, preprocessor, model):
    """Predict churn probability for new customers"""
    # Preprocess the data
    X_processed = preprocessor.transform(customer_data)
    
    # Make predictions
    churn_probability = model.best_model.predict_proba(X_processed)[:, 1]
    churn_prediction = model.best_model.predict(X_processed)
    
    return churn_probability, churn_prediction

# Example usage for new customer
print("\n" + "="*50)
print("EXAMPLE: Predicting churn for a new customer")
print("="*50)

# Sample new customer data
new_customer = pd.DataFrame({
    'Customer_Age': [35],
    'Dependent_count': [2],
    'Months_on_book': [24],
    'Education_Level': ['College'],
    'Income_Category': ['$40K - $60K'],
    'Card_Category': ['Silver'],
    'Credit_Limit': [5000.0],
    'Avg_Utilization_Ratio': [15.0],
    'Total_Trans_Amt': [3000.0],
    'Total_Trans_Ct': [25],
    'Avg_Trans_Amt': [120.0],
    'Contacts_Count_12_mon': [1],
    'Months_Inactive_12_mon': [0]
})

churn_prob, churn_pred = predict_churn(new_customer, preprocessor, churn_model)

print(f"Customer Profile:")
for col, val in new_customer.iloc[0].items():
    print(f"  {col}: {val}")

print(f"\nChurn Prediction:")
print(f"  Probability of churn: {churn_prob[0]:.4f} ({churn_prob[0]*100:.2f}%)")
print(f"  Predicted outcome: {'Will Churn' if churn_pred[0] == 1 else 'Will Stay'}")

# Risk categorization
if churn_prob[0] < 0.3:
    risk_level = "Low Risk"
elif churn_prob[0] < 0.7:
    risk_level = "Medium Risk"
else:
    risk_level = "High Risk"

print(f"  Risk Level: {risk_level}")

print("\n" + "="*50)
print("Model building complete!")
print("="*50)
