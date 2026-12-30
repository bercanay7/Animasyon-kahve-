"""Tek kare tam boy: python tek.py MODUL cikti.png zaman [ölçek]"""
import sys, importlib; from bez import yaz
m = importlib.import_module(sys.argv[1]); yaz(sys.argv[2], m.kare(float(sys.argv[3]), float(sys.argv[4]) if len(sys.argv) > 4 else 1.))
