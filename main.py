from src.generate_data import DataGenerator

generator = DataGenerator()

generator.generate_vendors()
from src.generate_data import DataGenerator

generator = DataGenerator()

print("=" * 50)
print("AI Invoice Fraud Detection Project")
print("=" * 50)

generator.generate_vendors()

generator.generate_purchase_orders()

print("=" * 50)
print("Day 2 Part 2 Completed Successfully")
print("=" * 50)
from src.generate_data import DataGenerator

generator = DataGenerator()

print("=" * 60)
print("AI Invoice Fraud Detection Project")
print("=" * 60)

generator.generate_vendors()

purchase_orders = generator.generate_purchase_orders()

generator.generate_invoices(purchase_orders)

print("=" * 60)
print("Day 2 Part 3 Completed Successfully")
print("=" * 60)
from src.generate_data import DataGenerator

generator = DataGenerator()

print("=" * 60)
print("AI Invoice Fraud Detection Project")
print("=" * 60)

generator.generate_vendors()

purchase_orders = generator.generate_purchase_orders()

invoices = generator.generate_invoices(purchase_orders)

generator.generate_payments(invoices)

generator.generate_fraud_labels(invoices)

print("=" * 60)
print("Day 2 Completed Successfully")
print("=" * 60)
from src.generate_data import DataGenerator

generator = DataGenerator()

print("=" * 60)
print("AI Invoice Fraud Detection Project")
print("=" * 60)

generator.generate_vendors()

purchase_orders = generator.generate_purchase_orders()

generator.generate_invoices(purchase_orders)

print("=" * 60)
print("Day 2 Part 3 Completed Successfully")
print("=" * 60)
#
from src.generate_data import DataGenerator

generator = DataGenerator()

print("=" * 60)
print("AI Invoice Fraud Detection Project")
print("=" * 60)

generator.generate_vendors()

purchase_orders = generator.generate_purchase_orders()

invoices = generator.generate_invoices(purchase_orders)

generator.generate_payments(invoices)

generator.generate_fraud_labels(invoices)

print("=" * 60)
print("Day 2 Completed Successfully")
print("=" * 60)
from src.data_loader import DataLoader
from src.preprocessing import DataPreprocessor
from src.validation import DataValidator


def main():

    loader = DataLoader()

    vendors = loader.load_vendor_data()

    print("=" * 60)
    print("Vendor Dataset")
    print("=" * 60)

    DataValidator.dataset_shape(vendors)
    DataValidator.column_types(vendors)
    DataValidator.check_missing(vendors)
    DataValidator.check_duplicates(vendors)

    vendors = DataPreprocessor.clean_dataframe(vendors)

    print("\nCleaning Completed Successfully")


if __name__ == "__main__":
    main()
    from src.data_loader import DataLoader
from src.preprocessing import DataPreprocessor
from src.validation import DataValidator
from src.data_merger import DataMerger


def main():

    loader = DataLoader()

    vendors = loader.load_vendor_data()
    purchase_orders = loader.load_purchase_orders()
    invoices = loader.load_invoices()
    payments = loader.load_payments()
    fraud = loader.load_fraud_labels()

    # Clean all datasets
    vendors = DataPreprocessor.clean_dataframe(vendors)
    purchase_orders = DataPreprocessor.clean_dataframe(purchase_orders)
    invoices = DataPreprocessor.clean_dataframe(invoices)
    payments = DataPreprocessor.clean_dataframe(payments)
    fraud = DataPreprocessor.clean_dataframe(fraud)

    # Merge
    merger = DataMerger()

    master = merger.merge_data(
        vendors,
        purchase_orders,
        invoices,
        payments,
        fraud
    )

    print("\nMaster Dataset Shape:")
    print(master.shape)

    print("\nFirst 5 Rows:")
    print(master.head())


if __name__ == "__main__":
    main()
    from src.data_merger import DataMerger

print(DataMerger)
import pandas as pd

from src.eda import EDA

df = pd.read_csv("data/processed/master_dataset.csv")

eda = EDA()

eda.dataset_overview(df)

eda.missing_values(df)

eda.descriptive_statistics(df)

eda.fraud_distribution(df)

eda.invoice_amount_distribution(df)

print("\nEDA Completed Successfully")
import pandas as pd

from src.feature_engineering import FeatureEngineer

df = pd.read_csv("data/processed/master_dataset.csv")

engineer = FeatureEngineer()

df = engineer.create_features(df)

df.to_csv(
    "data/processed/features.csv",
    index=False
)

print("=" * 60)
print("Feature Engineering Completed Successfully")
print("=" * 60)

print(df.head())
import pandas as pd

from src.model_training import ModelTrainer

df = pd.read_csv("data/processed/features.csv")

trainer = ModelTrainer()

X_train, X_test, y_train, y_test = trainer.prepare_data(df)

print("=" * 60)
print("Training Data Shape")
print("=" * 60)

print("X_train :", X_train.shape)
print("X_test  :", X_test.shape)
print("y_train :", y_train.shape)
print("y_test  :", y_test.shape)

import pandas as pd

from src.model_training import ModelTrainer

df = pd.read_csv("data/processed/features.csv")

trainer = ModelTrainer()

X_train, X_test, y_train, y_test = trainer.prepare_data(df)

best_model = trainer.train_models(
    X_train,
    X_test,
    y_train,
    y_test
)
from src.evaluation import ModelEvaluator

evaluator = ModelEvaluator()

evaluator.evaluate(
    best_model,
    X_test,
    y_test
)
trainer = ModelTrainer()

X_train, X_test, y_train, y_test = trainer.prepare_data(df)

best_model = trainer.train_models(
    X_train,
    X_test,
    y_train,
    y_test
)

from src.evaluation import ModelEvaluator

evaluator = ModelEvaluator()

evaluator.evaluate(
    best_model,
    X_test,
    y_test
)
from src.dashboard import Dashboard

dashboard = Dashboard()

dashboard.create_dashboard(df)
from src.database import DatabaseManager

db = DatabaseManager()

db.create_tables()

db.close()
from src.database import DatabaseManager

db = DatabaseManager()

db.create_tables()

db.load_csv_to_database()

db.show_record_count()

db.close()