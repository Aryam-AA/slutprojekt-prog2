"""Starts the chat application."""
import subprocess

print("Startar server...")

subprocess.Popen(["python", "server.py"])

print("Startar GUI...")

subprocess.Popen(["python", "gui.py"])
