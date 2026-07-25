#!/bin/bash
wkhtmltopdf /sdcard/relatorio_sabo_lgpd.html /sdcard/relatorio_$(date +%Y%m%d).pdf
echo "PDF gerado!"
