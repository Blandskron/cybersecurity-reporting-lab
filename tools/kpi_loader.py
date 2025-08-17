#!/usr/bin/env python3

import argparse, requests, json

def main():
    ap = argparse.ArgumentParser(description="Carga KPIs/Incidentes a la API del laboratorio")
    ap.add_argument("--api", default="http://localhost:8000", help="Base URL API")
    ap.add_argument("--kind", required=True, help="Tipo de incidente p.ej. login_bruteforce")
    ap.add_argument("--desc", required=True, help="Descripción")
    args = ap.parse_args()

    url = f"{args.api}/metrics/incidents"
    payload = {"kind": args.kind, "description": args.desc}
    r = requests.post(url, json=payload)
    print(r.status_code, r.text)

if __name__ == "__main__":
    main()
