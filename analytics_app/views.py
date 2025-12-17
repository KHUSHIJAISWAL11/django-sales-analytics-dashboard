from django.shortcuts import render, redirect
from django.http import JsonResponse
import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, 'data')

if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

CSV_PATH = os.path.join(DATA_DIR, 'sales_data.csv')


# ===============================
# UPLOAD PAGE (FIRST PAGE)
# ===============================
def upload_file(request):
    if request.method == "POST":
        csv_file = request.FILES.get('file')

        if csv_file:
            with open(CSV_PATH, 'wb+') as destination:
                for chunk in csv_file.chunks():
                    destination.write(chunk)

            return redirect('dashboard')

    return render(request, 'upload.html')
# DASHBOARD PAGE
# ===============================
def dashboard(request):
    return render(request, 'dashboard.html')


# ===============================
# DATA API FOR CHARTS
# ===============================




def refresh_data(request):
    if not os.path.exists(CSV_PATH):
        return JsonResponse({"error": "CSV not uploaded yet"}, status=400)

    # ✅ FIX ENCODING ISSUE
    df = pd.read_csv(CSV_PATH, encoding='latin1')

    # 🔍 Debug columns
    print("CSV Columns:", df.columns.tolist())

    # 🔧 Clean column names
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # ✅ Safety checks
    if 'productline' not in df.columns:
        return JsonResponse({
            "error": "Column 'productline' missing",
            "available_columns": df.columns.tolist()
        }, status=400)

    if 'sales' not in df.columns:
        return JsonResponse({
            "error": "Column 'sales' missing",
            "available_columns": df.columns.tolist()
        }, status=400)

    grouped = df.groupby('productline')['sales'].sum()

    return JsonResponse({
        "labels": grouped.index.tolist(),
        "values": grouped.values.tolist()
    })
