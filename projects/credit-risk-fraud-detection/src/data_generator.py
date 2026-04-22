"""
Synthetic Data Generator for Credit Risk & Fraud Detection
Generates realistic customer transaction and credit history data
"""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

class SyntheticDataGenerator:
    def __init__(self, num_customers=100000, seed=42):
        self.num_customers = num_customers
        np.random.seed(seed)
    
    def generate_customer_demographics(self):
        """Generate customer demographic data"""
        customers = pd.DataFrame({
            'CustomerID': range(1, self.num_customers + 1),
            'Age': np.random.uniform(18, 80, self.num_customers).astype(int),
            'Income': np.random.exponential(40000, self.num_customers),
            'EmploymentStatus': np.random.choice(['Employed', 'Self-Employed', 'Unemployed'], self.num_customers),
            'Location': np.random.choice(['NY', 'CA', 'TX', 'FL', 'IL'], self.num_customers),
            'CreditUtilization': np.random.uniform(0, 1, self.num_customers),
        })
        return customers
    
    def generate_credit_history(self):
        """Generate credit history"""
        credit = pd.DataFrame({
            'CustomerID': range(1, self.num_customers + 1),
            'PaymentHistory': np.random.uniform(0, 1, self.num_customers),
            'AccountAge': np.random.exponential(60, self.num_customers),
            'NumAccounts': np.random.poisson(3, self.num_customers),
            'Delinquencies': np.random.binomial(5, 0.1, self.num_customers),
            'DefaultHistory': np.random.choice([0, 1], self.num_customers, p=[0.92, 0.08]),
        })
        return credit
    
    def generate_transactions(self, num_transactions=500000):
        """Generate transaction data"""
        transactions = pd.DataFrame({
            'TransactionID': range(1, num_transactions + 1),
            'CustomerID': np.random.randint(1, self.num_customers + 1, num_transactions),
            'Amount': np.random.lognormal(5, 2, num_transactions),
            'MerchantCategory': np.random.choice(['Electronics', 'Grocery', 'Gas', 'Restaurant'], num_transactions),
            'Date': [datetime.now() - timedelta(days=x) for x in np.random.randint(0, 1825, num_transactions)],
            'IsFraud': np.random.binomial(1, 0.032, num_transactions),  # 3.2% fraud rate
        })
        return transactions
    
    def generate_datasets(self):
        """Generate all datasets"""
        print("Generating customer demographics...")
        customers = self.generate_customer_demographics()
        
        print("Generating credit history...")
        credit = self.generate_credit_history()
        
        print("Generating transactions...")
        transactions = self.generate_transactions()
        
        return {
            'customers': customers,
            'credit': credit,
            'transactions': transactions
        }

if __name__ == "__main__":
    generator = SyntheticDataGenerator(num_customers=100000)
    data = generator.generate_datasets()
    
    print("\n✅ Data generation complete!")
    print(f"   Customers: {len(data['customers'])}")
    print(f"   Credit records: {len(data['credit'])}")
    print(f"   Transactions: {len(data['transactions'])}")
