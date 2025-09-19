from js import document

def compute_average(event=None):
    try:
        score1 = float(document.getElementById("score1").value or 0)
        score2 = float(document.getElementById("score2").value or 0)

        avg = (score1 + score2) / 2
        document.getElementById("average").innerText = str(round(avg, 1))
        document.getElementById("result").innerText = "Yes" if avg >= 75 else "No"
    except Exception as e:
        document.getElementById("average").innerText = "Error"
        document.getElementById("result").innerText = "-"
