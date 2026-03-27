#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
api/index.py — Vercel Serverless 入口
Vercel 會把所有請求路由到這裡
"""
import sys, os

# 讓 Python 找到根目錄的 modules/ 和 company_data.py
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from flask import Flask, render_template, jsonify
from flask_cors import CORS
import json

app = Flask(
    __name__,
    template_folder=os.path.join(ROOT, "templates"),
)
CORS(app)

# ── 載入設定 ──────────────────────────────────────────────────────────────────
def load_config():
    with open(os.path.join(ROOT, "config.json"), encoding="utf-8") as f:
        return json.load(f)

# ── 頁面 ──────────────────────────────────────────────────────────────────────
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/config")
def get_config():
    return jsonify(load_config())

# ── 動態載入後端模組 ──────────────────────────────────────────────────────────
cfg = load_config()
mods = cfg.get("modules", {})

def _on(keys):
    return any(mods.get(k, {}).get("enabled", True) for k in keys)

if _on(["financials","exec_summary","charts","dupont","dcf_valuation",
        "pe_valuation","scenario_analysis","risk_analysis","catalyst_timeline",
        "recommendation","peers_comparison","thesis","forecast_slider"]):
    from modules.financials import bp as fin_bp
    app.register_blueprint(fin_bp)

if _on(["technical_analysis","smart_money"]):
    from modules.technical import bp as tech_bp
    app.register_blueprint(tech_bp)

# Vercel 需要這個變數名稱
handler = app
