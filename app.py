from flask import Flask, request, redirect

app = Flask(__name__)

# --- MEMORY ---
RESTAURANTS = {
    "havmor": {
        "name": "Havmor Restaurant",
        "google_link": "https://www.google.com/maps", 
        "manager_email": "manager@havmor.com" 
    },
    "lapinoz": {
        "name": "La Pino'z Pizza",
        "google_link": "https://www.google.com/maps",
        "manager_email": "owner@lapinoz.com"
    }
}

# --- EYES (The New Design) ---
@app.route('/review/<restaurant_id>')
def show_rating_page(restaurant_id):
    restaurant = RESTAURANTS.get(restaurant_id)
    if not restaurant: return "Error: Restaurant not found!"

    # I am using CSS (Style) here to make the stars look like a single row
    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <style>
            body {{
                font-family: sans-serif;
                text-align: center;
                background-color: #fafafa;
                padding-top: 50px;
            }}
            .star-container {{
                display: flex;
                flex-direction: row-reverse; /* This makes the hover effect work correctly */
                justify-content: center;
                gap: 10px;
            }}
            /* Hide the ugly radio buttons */
            input[type="radio"] {{
                display: none;
            }}
            /* Style the Stars */
            label {{
                font-size: 50px;
                color: #ddd; /* Grey by default */
                cursor: pointer;
                transition: color 0.2s;
            }}
            /* Magic: Change color when clicked or hovered */
            input[type="radio"]:checked ~ label {{
                color: #ffc107; /* Gold */
            }}
            label:hover, label:hover ~ label {{
                color: #ffc107;
            }}
            button {{
                background-color: #333;
                color: white;
                padding: 15px 30px;
                border: none;
                border-radius: 5px;
                font-size: 18px;
                margin-top: 20px;
                cursor: pointer;
            }}
        </style>
    </head>
    <body>
        <h1>Rate {restaurant['name']}</h1>
        <p>How was your experience?</p>

        <form action="/process/{restaurant_id}" method="POST">
            <div class="star-container">
                <!-- We use 5-4-3-2-1 order because of the 'row-reverse' CSS trick -->
                <input type="radio" id="star5" name="stars" value="5" required>
                <label for="star5">★</label>

                <input type="radio" id="star4" name="stars" value="4">
                <label for="star4">★</label>

                <input type="radio" id="star3" name="stars" value="3">
                <label for="star3">★</label>

                <input type="radio" id="star2" name="stars" value="2">
                <label for="star2">★</label>

                <input type="radio" id="star1" name="stars" value="1">
                <label for="star1">★</label>
            </div>
            <br>
            <button type="submit">Submit Review</button>
        </form>
    </body>
    </html>
    """

# --- BRAIN (Logic) ---
@app.route('/process/<restaurant_id>', methods=['POST'])
def process_rating(restaurant_id):
    user_rating = int(request.form['stars'])
    restaurant = RESTAURANTS.get(restaurant_id)

    if user_rating > 3:
        return redirect(restaurant['google_link'])
    else:
        return f"""
        <div style="text-align:center; font-family:sans-serif; margin-top:50px;">
            <h1>We are sorry! 😔</h1>
            <p>Please tell us what went wrong.</p>
            <form action="/send_email/{restaurant_id}" method="POST">
                <textarea name="complaint" rows="5" cols="30" placeholder="Type here..."></textarea><br><br>
                <button type="submit">Send to Manager</button>
            </form>
        </div>
        """

@app.route('/send_email/<restaurant_id>', methods=['POST'])
def send_email_to_owner(restaurant_id):
    restaurant = RESTAURANTS.get(restaurant_id)
    complaint_text = request.form['complaint']
    print(f"--- EMAIL TO {restaurant['manager_email']} ---")
    print(f"Complaint: {complaint_text}")
    return "<h1>Thank You. We will improve.</h1>"

if __name__ == '__main__':
    app.run(debug=True)