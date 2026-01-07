#!/bin/bash
EXPORT_DIR=~/lambda_exports

# Limpiar TODO antes de empezar
rm -rf package layer
rm -f $EXPORT_DIR/layer.zip $EXPORT_DIR/deploy.zip

# Crear carpetas
mkdir -p package layer/python $EXPORT_DIR

# Instalar dependencias para layer
pip install -r requirements.txt -t layer/python/ --quiet

# Copiar código
cp -r src package/
cp lambda_function.py package/

# Limpiar archivos innecesarios - layer
find layer/python -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null
find layer/python -type f -name "*.pyc" -delete
find layer/python -type d -name "*.dist-info" -exec rm -rf {} + 2>/dev/null
find layer/python -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null

# Limpiar archivos innecesarios - código
find package -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null
find package -type f -name "*.pyc" -delete

# Empaquetar layer
cd layer && zip -r $EXPORT_DIR/layer.zip python --quiet

# Empaquetar código
cd ../package && zip -r $EXPORT_DIR/deploy.zip . --quiet

# Limpiar carpetas temporales
cd .. && rm -rf package layer

echo "✓ layer.zip creado en $EXPORT_DIR"
echo "✓ deploy.zip creado en $EXPORT_DIR"