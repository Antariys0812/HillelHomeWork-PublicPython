import requests


class Rover():
    BASE_URL = "https://images-api.nasa.gov"
    # Пошук зображень
    search_url = f"{BASE_URL}/search"
    search_params = {
        "q": "Curiosity rover Mars",  # пошуковий запит
        "media_type": "image",  # тільки зображення
        "page_size": 20  # щоб було з чого вибрати
    }

    def __init__(self):
        self.nasa_id_lst = []

    def get_first_json(self, param=None, exp_status_code=200):
        response = requests.get(url=f'{self.search_url}', params=self.search_params, timeout=(1,1))
        return response.json()

    def nasa_id_get(self):
        if self.nasa_id_lst:
            return self.nasa_id_lst
        response_json = self.get_first_json()
        response = response_json['collection']['items']
        for item in response:
            self.nasa_id_lst.append(item['data'][0]['nasa_id'])
        return self.nasa_id_lst

    def get_assets(self, index):
        nasa_id = self.nasa_id_get()[index]
        response = requests.get(url=f'{self.BASE_URL}/asset/{nasa_id}', timeout=(1,1))
        return response.json()

    def get_jpg_url(self, index):
        nasa_id_data = self.get_assets(index)['collection']['items']
        for item in nasa_id_data:
            if item['href'].endswith('.jpg'):
                return item['href']

    def image_upload(self, index):
        response = requests.get(url=f'{self.get_jpg_url(index)}')
        with open(f'mars_photo{index + 1}.jpg', "wb") as file:
            file.write(response.content)


rover = Rover()
rover.image_upload(0)
rover.image_upload(1)
print("Зображення успішно завантажено!")
