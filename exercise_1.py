import requests
import json

def main():
    url = "https://student-info-api.netlify.app/.netlify/functions/submit_student_info"

    data = {
        "UCID": "ak2774", 
        "first_name": "Abhinav",
        "last_name": "Karthik Narayanan",
        "github_username": "abhinavkarthikn",
        "discord_username": "akarthik_02",
        "favorite_cartoon": "Tom and Jerry",
        "favorite_language": "Python",
        "movie_or_game_or_book": "Gran Turismo 7",
        "section": "103"
    }

    try:
        response = requests.post(url, json=data, headers={"Content-Type": "application/json"})

        print("Status:", response.status_code)
        print("Response:", response.text)

    except requests.exceptions.RequestException as e:
        print("Error:", e)

if __name__ == "__main__":
    main()
