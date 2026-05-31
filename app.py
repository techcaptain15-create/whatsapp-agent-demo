from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    msg = request.args.get("msg","").lower()

    if "logo" in msg:
        return "Namaste! Main professional logo design bana sakta hu. Aapke business ka naam kya hai?"

    elif "poster" in msg:
        return "Poster design available hai. Poster kis purpose ke liye hai? Coaching, Shop, Event ya Offer?"

    elif "thumbnail" in msg:
        return "YouTube Thumbnail available hai. Video kis topic par hai?"

    elif "instagram" in msg:
        return "Instagram Design available hai. Post, Story ya Reel Cover chahiye?"

    elif "price" in msg:
        return "Basic design ?199 se start hota hai. Final price project par depend karegi."

    elif "contact" in msg:
        return "Kripya apna naam aur contact number bhejiye. Main jaldi reply karunga."

    elif "portfolio" in msg:
        return "Portfolio available hai. Kripya apni requirement bataye."

    return "Graphic Design Assistant. Logo, Poster, Thumbnail, Instagram, Price, Contact ya Portfolio likhiye."

if __name__ == "__main__":
    app.run(debug=True)
