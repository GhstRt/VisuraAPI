import requests

def send_request(model, api_key, image_url, prompt):
    response = requests.post(
        url=f"https://queue.fal.run/fal-ai/{model}",
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Key {api_key}",
        },
        json={
            "prompt": prompt,
            "image_url": image_url,
        }
    )

    if response.ok:
        data = response.json()
        request_id = data.get("request_id")
        return request_id
    else:
        print("İstek başarısız:", response.status_code, response.text)
        return None

def check_process(api_key, model, request_id):
    url = f"https://queue.fal.run/fal-ai/{model}/requests/{request_id}/status"

    headers = {
        "Authorization": f"Key {api_key}",
    }

    response = requests.get(url, headers=headers)

    if response.ok:
        return response.json()  # JSON cevabı döner (örneğin {"status": "completed", ...})
    else:
        print("Hata:", response.status_code, response.text)
        return None


def get_result(api_key, model, request_id):
    url = f"https://queue.fal.run/fal-ai/{model}/requests/{request_id}"

    headers = {
        "Authorization": f"Key {api_key}",
    }

    response = requests.get(url, headers=headers)

    if response.ok:
        return response.json()  # JSON cevabı döner (örneğin {"status": "completed", ...})
    else:
        print("Hata:", response.status_code, response.text)
        return None
