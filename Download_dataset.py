import os
from kaggle.api.kaggle_api_extended import KaggleApi

# Authenticate using credentials
api = KaggleApi()
api.authenticate()

# Download and extract
print("Downloading dataset...")
api.dataset_download_files('osamahosamabdellatif/high-quality-invoice-images-for-ocr', path='./kaggle_data', unzip=True)
print("Download complete!")

# List downloaded files
print("\nDirectory structure:")
for root, dirs, files in os.walk('./kaggle_data'):
    level = root.replace('./kaggle_data', '').count(os.sep)
    indent = ' ' * 2 * level
    print(f'{indent}{os.path.basename(root)}/')
    subindent = ' ' * 2 * (level + 1)
    for file in sorted(files)[:10]:  # Show first 10 files
        print(f'{subindent}{file}')
    if len(files) > 10:
        print(f'{subindent}... and {len(files) - 10} more files')
