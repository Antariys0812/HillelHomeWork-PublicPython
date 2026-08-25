import logging
import requests
from requests.auth import HTTPBasicAuth
logger_api = logging.getLogger('api')

class ApiSession:

    def __init__(self , token = None):
        self.basic = HTTPBasicAuth('test_user', 'test_pass')
        self.base_url = "http://127.0.0.1:8080"
        self.session = requests.Session()
        self.__token = token

    def get_token(self):
        resp = self.session.post(url=f'{self.base_url}/auth',
                                 auth=self.basic)
        if resp.status_code != 200:
            raise AttributeError("Authentication failed")
        token = resp.json().get('access_token')
        if token is None:
            raise AttributeError("Something problem with token")
        self.__token = token

    def auth(self):
        if self.__token is None:
            self.get_token()
        self.session.headers.update({'Authorization': 'Bearer ' + self.__token})

    def get_cars(self, **kwargs):
        self.auth()
        logger_api.info(f'Request -> Method: GET for url:{self.base_url}{kwargs.get("path")}{kwargs.get("params")}')
        resp = self.session.get(url=f'{self.base_url}{kwargs.get("path")}', params=kwargs.get("params"))
        logger_api.info(f'Response <- status code: {resp.status_code} resp:{resp.json()}')
        return resp.json()
