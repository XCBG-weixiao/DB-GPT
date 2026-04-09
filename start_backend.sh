#!/bin/bash
cd /home/ysq/code/crj/DB-GPT-main
source /home/ysq/miniconda3/bin/activate didata
python -m uvicorn Didata_app.Didata_server:app --host 0.0.0.0 --port 5670
