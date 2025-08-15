{\rtf1\ansi\ansicpg1252\cocoartf2822
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs24 \cf0 import os\
from fastapi import FastAPI, HTTPException\
from app import sync_once  # reuse your existing code\
\
app = FastAPI()\
SYNC_SECRET = os.environ.get("SYNC_SECRET", "").strip()\
\
@app.get("/health")\
def health():\
    return \{"ok": True\}\
\
@app.post("/sync")\
def sync(key: str):\
    if not SYNC_SECRET or key != SYNC_SECRET:\
        raise HTTPException(status_code=401, detail="bad key")\
    sync_once()\
    return \{"status": "synced"\}}