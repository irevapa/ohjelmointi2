def get_airport_by_icao(icao):
    conn = sqlite3.connect("airports.db")
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()

    cur.execute(
        "SELECT icao, name, municipality FROM airport WHERE icao = ?",
        (icao.upper(),)
    )
    row = cur.fetchone()
    conn.close()
    return row

@app.route("/kentta/<icao>")
def kentta(icao):
    airport = get_airport_by_icao(icao)

    if airport is None:
        return jsonify({"error": "Airport not found"}), 404

    return jsonify({
        "ICAO": airport["icao"],
        "Name": airport["name"],
        "Municipality": airport["municipality"]
    })
