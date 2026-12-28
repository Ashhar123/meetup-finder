# Meetup Finder 📍

A Python CLI tool that calculates the geographic midpoint for **2 or more friends** and discovers nearby public hangout spots (cafés, parks, libraries, malls, and cultural landmarks) using the **Google Places API (New)**.

## If You Love This Please [Buy Me a Coffee](https://buymeacoffee.com/ashhar996ar)

## Features

* **Dynamic Group Support:** Enter locations for any number of friends (`2`, `3`, `4+`).

* **Geographic Midpoint & Distances:** Computes the average latitude/longitude midpoint and reports each friend's straight-line travel distance in kilometers using `geopy` (`geodesic`).

* **Auto-Expanding Search Radius:** Automatically searches within `1000m`, then expands to `2500m` and `5000m` if no spots are found nearby.

* **Direct Google Maps Links:** Outputs a clickable pin for the exact midpoint plus direct Google Maps links for every recommended venue.

* **Secure API Key Handling:** Loads your Google Places API key from a local `.env` file so secrets never get committed to GitHub.

## Project Structure

```
meetup/
├── Meetup.py           # Main CLI application
├── requirements.txt    # Python dependencies
├── .gitignore          # Keeps .env and cache files out of Git
├── .env                # Local API key (DO NOT COMMIT)
└── README.md           # Project documentation

```

## Prerequisites

* **Python 3.8+**

* A **Google Cloud** project with billing enabled (such as the Google Cloud Free Trial)

* **Places API (New)** enabled (`places.googleapis.com`)

## How to Get Your Own Google Places API Key

1. **Create a Google Cloud Project:**
   * Go to the [Google Cloud Console](https://console.cloud.google.com/) and sign in with your Google account.
   * Click the project dropdown at the top-left and select **New Project**. Give it a name (e.g., `meetup-finder`) and click **Create**.

2. **Link a Billing Account:**
   * Open the left navigation menu and go to **Billing**.
   * Link your billing account (Google Cloud offers a Free Trial with credits for new accounts). Make sure billing is linked to the **exact same project** you just created.

3. **Enable Places API (New):**
   * Go to **APIs & Services → Library**.
   * Search for **Places API (New)** (make sure it is the *(New)* version, `places.googleapis.com`, not the legacy Places API).
   * Click **Enable**.

4. **Create and Restrict Your API Key:**
   * Go to **APIs & Services → Credentials**.
   * Click **+ Create Credentials → API key**.
   * Once created, click on your new key to open its settings.
   * Under **API restrictions**, select **Restrict key**, choose **Places API (New)** from the dropdown, and click **Save**. *(Restricting the key protects you from unauthorized use if it ever leaks.)*

5. **Copy Your Key:**
   * Click **Show key** in the Credentials list and copy it—you'll paste this into your local `.env` file below.

## Installation & Setup

1. **Clone the repository:**

   ```
   git clone https://github.com/<your-username>/meetup-finder.git
   cd meetup-finder
   
   ```

2. **Install dependencies:**

   ```
   pip install -r requirements.txt
   
   ```

3. **Create a `.env` file in the project root:**

   ```
   API=your_google_places_api_key_here
   
   ```

   *(Make sure there are no quotes or extra spaces around the `=` sign.)*

## Usage

Run the script from inside the project directory:

```
python Meetup.py

```

### Example Session

```
How many friends are meeting? 4
Friend 1 location: Magarpatta, Pune
Friend 2 location: NIBM, Pune
Friend 3 location: Balewadi Highstreet
Friend 4 location: Kondhwa

Midpoint is: (18.5049, 73.8771)
Open meeting spot: https://www.google.com/maps?q=18.5049,73.8771
Friend 1 travels (km): 5.35
Friend 2 travels (km): 5.89
Friend 3 travels (km): 12.78
Friend 4 travels (km): 3.48

Nearby public spots (within 1000m):
- Kumar Pacific mall (Shopping Mall): https://maps.google.com/?cid=...
- Fashion Street Pune (Market): https://maps.google.com/?cid=...
- Cafe Coffee Day (Cafe): https://maps.google.com/?cid=...

```

## How It Works

1. **Geocoding:** Converts each friend's typed location into `(latitude, longitude)` coordinates via `geopy`'s `Nominatim` geocoder.

2. **Midpoint Calculation:** Averages all valid latitudes and longitudes:
   

   $$
   \text{mid\_lat} = \frac{1}{n}\sum_{i=1}^{n} \text{lat}_i, \quad \text{mid\_lon} = \frac{1}{n}\sum_{i=1}^{n} \text{lon}_i
   $$

3. **Distance Reporting:** Uses `geodesic` distance to show how far each friend travels to the midpoint.

4. **Venue Lookup:** Sends a `POST` request to `https://places.googleapis.com/v1/places:searchNearby` with a field mask for display name, category, address, and Maps URI across these place types:

   * `cafe`, `coffee_shop`, `park`, `library`, `cultural_landmark`, `shopping_mall`

## Troubleshooting

* **`403 PERMISSION_DENIED` / `Key loaded: False Length: 0`**

  * Confirm `.env` is saved in the same folder as `Meetup.py` (not `.env.txt`) and contains `API=...`.

  * Double-check that **Places API (New)** (not just the legacy Places API) is enabled and allowed on your API key.

* **No spots found even within 5 km**

  * Verify your input locations include city names (e.g., `NIBM, Pune` instead of just `NIBM`) so the midpoint lands in the right region.

## Roadmap

* [ ] Fairness scoring model (penalizing spots with a large `max - min` commute spread)

* [ ] Live traffic-aware travel times via Google Routes API

* [ ] Lightweight ML predictor for commute delay factors

* [ ] Web interface with Streamlit

## License

MIT License — feel free to use, modify, and share.
