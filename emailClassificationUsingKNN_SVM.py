import os
import pandas as pd
import kagglehub
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report, precision_score, recall_score, f1_score

RANDOM_SEED = 42

path = kagglehub.dataset_download("balaka18/email-spam-classification-dataset-csv")
DATA_PATH = os.path.join(path, "emails.csv")

if not os.path.exists(DATA_PATH):
    raise FileNotFoundError(f"Dataset {DATA_PATH} not found.")

df = pd.read_csv(DATA_PATH)
print("Dataset shape:", df.shape)
print(df.head())

if "Prediction" not in df.columns:
    raise ValueError("Target column 'Prediction' not found in dataset!")

X = df.drop(columns=["Email No.", "Prediction"], errors="ignore")
y = df["Prediction"]

print("\nClass distribution:")
print(y.value_counts())

if y.value_counts().min() >= 2:
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=RANDOM_SEED
    )
    print("Used stratified split")
else:
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=RANDOM_SEED
    )
    print("Class imbalance detected → Used random split")

scaler = StandardScaler(with_mean=False)
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

knn = KNeighborsClassifier(n_neighbors=5, metric="cosine")
knn.fit(X_train, y_train)
y_pred_knn = knn.predict(X_test)

svm = SVC(kernel="linear", probability=True, random_state=RANDOM_SEED)
svm.fit(X_train, y_train)
y_pred_svm = svm.predict(X_test)

def evaluate_model(y_true, y_pred, name="Model"):
    acc = accuracy_score(y_true, y_pred)
    cm = confusion_matrix(y_true, y_pred)
    precision = precision_score(y_true, y_pred, average='binary')
    recall = recall_score(y_true, y_pred, average='binary')
    f1 = f1_score(y_true, y_pred, average='binary')

    print(f"\n--- {name} Performance ---")
    print(f"Accuracy: {acc:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall: {recall:.4f}")
    print(f"F1-Score: {f1:.4f}")
    print("Confusion Matrix:\n", cm)
    print("Classification Report:\n", classification_report(y_true, y_pred))
    return acc

acc_knn = evaluate_model(y_test, y_pred_knn, "KNN")
acc_svm = evaluate_model(y_test, y_pred_svm, "SVM")

print("\n--- Model Comparison ---")
print(f"KNN Accuracy: {acc_knn:.4f}")
print(f"SVM Accuracy: {acc_svm:.4f}")

if acc_svm > acc_knn:
    print("SVM performed better for this dataset.")
elif acc_svm < acc_knn:
    print("KNN performed better for this dataset.")
else:
    print("Both performed equally well.")

minority_ratio = y.value_counts().min() / len(y)
if minority_ratio < 0.05:
    print("WARNING: Dataset is highly imbalanced (<5% in one class). Accuracy may be misleading.")
