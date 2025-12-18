import requests
import os

url = "http://127.0.0.1:8000/analyze_video"
# This is the path to find the file on YOUR computer to upload it
video_to_upload = "inputs/poultry_test.mp4" 

print("🚀 Starting AI Analysis...")

try:
    with open(video_to_upload, "rb") as f:
        # Just send the filename, not the full path, to the server
        files = {"file": ("poultry_test.mp4", f, "video/mp4")}
        response = requests.post(url, files=files)
    
    print("\n✅ ANALYSIS COMPLETE!")
    print(response.json())

except Exception as e:
    print(f"❌ Error: {e}")