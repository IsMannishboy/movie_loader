import requests

first = "https://cdn8.lomont.site/content/stream/films/fallout.s02e03.1080p.h264.aac.webrip.leproduction_1282477/hls/1080/segment"
output_file = "fallout.ts"

with open(output_file, "wb") as f:
    for i in range(650):
        if i == 0:
            continue
        url = f"{first}{i}.ts" 
        r = requests.get(url)
        if r.status_code == 200:
            f.write(r.content)
        else:
            print(f"error {i}")

