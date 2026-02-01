#!/bin/bash

# Sanal ortam klasör ismi
VENV_DIR=".venv"

# Python3 kontrolü
if ! command -v python3 &> /dev/null
then
    echo "Python3 bulunamadı. Lütfen Python3 yükleyin."
    exit 1
fi

# Sanal ortam yoksa oluştur
if [ ! -d "$VENV_DIR" ]; then
    echo "Sanal ortam (virtual environment) oluşturuluyor: $VENV_DIR..."
    python3 -m venv $VENV_DIR
else
    echo "Sanal ortam zaten mevcut."
fi

# Ortamı aktif et
source $VENV_DIR/bin/activate

# Pip güncelle
pip install --upgrade pip

# Gereksinimleri yükle
if [ -f "requirements.txt" ]; then
    echo "Kütüphaneler requirements.txt üzerinden yükleniyor..."
    pip install -r requirements.txt
else
    echo "requirements.txt dosyası bulunamadı!"
fi

echo "Kurulum tamamlandı. Sanal ortam şu an aktif."