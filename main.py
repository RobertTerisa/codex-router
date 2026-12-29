import urllib.request
import json


class Model_Information:
    def __init__(self , model_name:str , api_key:str ,base_url:str):
        self.model_name = model_name
        self.api_key = api_key
        self.base_url = base_url

def gain_request(model_information:Model_Information  ,message):
    #本函数用于接收上游传递的模型信息然后调用api
    body = {"model":model_information.model_name,
            "input":message,
            "stream":True}
    
    req = urllib.request.Request(model_information.base_url+"/responses",
                                 data = json.dumps(body).encode(),
                                 headers={"Content-Type":"application/json",
                                          "Authorization":"Bearer {}".format(model_information.api_key)})

    try:
        return urllib.request.urlopen(req)
    except urllib.request.HTTPError:
        return urllib.request.HTTPError
