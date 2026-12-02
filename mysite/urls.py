import os
import platform
from django.http import HttpResponse, JsonResponse
from django.urls import path


def home(request):
    html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Demo Django — PaaS Privée</title>
  <style>
    body {{
      margin: 0; font-family: system-ui, sans-serif;
      background: #0b1324; color: #f8fafc;
      min-height: 100vh; display: grid; place-items: center; padding: 1.5rem;
    }}
    .card {{
      max-width: 520px; width: 100%; background: #111c33;
      border: 1px solid #1e3a5f; border-radius: 16px; padding: 2rem;
      box-shadow: 0 20px 50px rgba(0,0,0,.4);
    }}
    .badge {{
      display: inline-block; padding: .3rem .75rem; border-radius: 999px;
      background: rgba(16,185,129,.15); color: #34d399; font-weight: 700; font-size: .8rem;
    }}
    h1 {{ margin: .9rem 0 .5rem; font-size: 1.65rem; }}
    p {{ color: #94a3b8; line-height: 1.6; }}
    .meta {{
      margin-top: 1.25rem; padding-top: 1rem; border-top: 1px solid #1e293b;
      font-family: monospace; font-size: .85rem; color: #cbd5e1;
    }}
  </style>
</head>
<body>
  <div class="card">
    <span class="badge">● Django + Gunicorn + Nginx</span>
    <h1>Application Django en ligne !</h1>
    <p>Déployée automatiquement sur Proxmox VE via Terraform et la plateforme PaaS privée.</p>
    <div class="meta">
      Host : {os.uname().nodename if hasattr(os, "uname") else platform.node()}<br>
      Python : {platform.python_version()}<br>
      Endpoint : /health
    </div>
  </div>
</body>
</html>"""
    return HttpResponse(html)


def health(request):
    return JsonResponse({"status": "ok", "framework": "django", "python": platform.python_version()})


urlpatterns = [
    path("", home),
    path("health", health),
]
