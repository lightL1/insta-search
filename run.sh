#!/bin/bash

if ! command -v dialog &> /dev/null
then
    echo "dialog não instalado. Instale com: sudo apt install dialog"
    exit 1
fi

TERMO=$(dialog --stdout --inputbox "Digite nome, username ou hashtag:" 10 50)

if [ -z "$TERMO" ]; then
  exit 0
fi

python3 engine.py "$TERMO" | dialog --stdout --textbox /dev/stdin 25 80
