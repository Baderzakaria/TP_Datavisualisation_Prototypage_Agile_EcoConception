# 📊 Sample Data Files

This directory contains small sample files for testing and development purposes.

## 🗂️ **Sample Files Included:**

### **Data Files (`sample/data/`):**
- `sample_world_data.csv` (28KB) - First 100 rows of world real estate data
- `sample_processed_data.csv` (19KB) - First 50 rows of processed data
- `sample_X_train.csv` (967B) - First 20 rows of training features
- `sample_y_train.csv` (180B) - First 20 rows of training targets

### **Model Files (`sample/models/`):**
- `sample_model.pkl` (20KB) - Small trained model for testing

## 🚫 **Heavy Files Excluded:**

The following large files are excluded from git but available locally:
- `data/world_real_estate_data(147k).csv` (41MB)
- `data/processed_world_real_estate_data.csv` (51MB)
- `data/features_matrix.csv` (5.5MB)
- `data/X_train.csv` (4.4MB)
- `data/X_test.csv` (1.1MB)
- `data/y_train.csv` (931KB)
- `data/y_test.csv` (233KB)
- `data/target_vector.csv` (1.2MB)
- `data/generated_real_estate_dataset.csv` (1.1MB)

## 🎯 **Usage:**

These sample files allow you to:
- Test the code without downloading heavy data
- Run unit tests
- Verify the pipeline works
- Develop new features

For full training, use the complete datasets available in the `data/` directory.

## 📝 **Note:**

The sample files are automatically included in git via `.gitignore` exceptions.
