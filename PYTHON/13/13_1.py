from flask import Flask, jsonify
import math
import sqlite3

app = Flask(__name__)

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

@app.route("/alkuluku/<int:luku>")
def alkuluku(luku):
    return jsonify({
        "Number": luku,
        "isPrime": is_prime(luku)
    })
