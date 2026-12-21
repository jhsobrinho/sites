#!/usr/bin/env python3
"""Gera LPs segmentadas /lp/whatsapp/<nicho>/ do mavix a partir do template base.
Reusa o build() do gerador do algo (lp_segments.py compartilhado)."""
import os, sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "algoritmovivo", "_dev", "build"))
from gen_lps import generate

HERE = os.path.dirname(__file__)
generate(os.path.join(HERE, "..", "..", "public", "lp", "whatsapp", "index.html"),
         os.path.join(HERE, "..", "..", "public", "lp", "whatsapp"),
         domain='mavix-ai.com.br', brand='Mavi')
