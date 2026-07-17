import requests

class Server_Tester():

    BASE_URL = 'http://127.0.0.1:8080'
    filename = 'mars_photo1.jpg'

    def image_upload(self, exp_status_code = 201):
        with open(self.filename, "rb") as file:
            files = {"image": file}
            response = requests.post(url=f'{self.BASE_URL}/upload', files=files)
        print("Статус-код:", response.status_code)
        print("Відповідь сервера:", response.json())

    def image_get(self):
        response = requests.get(url=f'{self.BASE_URL}/image/{self.filename}', headers = {"Content-Type": "text"})
        print("Статус-код:", response.status_code)
        print("Відповідь сервера:", response.json())

    def image_delete(self):
        response = requests.delete(url=f'{self.BASE_URL}/delete/{self.filename}')
        print("Статус-код:", response.status_code)
        print("Відповідь сервера:", response.json())

server = Server_Tester()
server.image_upload()
server.image_get()
server.image_delete()