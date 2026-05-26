
class Mymiddleware:
    def __init__(self,get_response):
        self.get_response = get_response

    def __call__(self,request):
        print("This is before view")
        response = self.get_response(request)
        print("This is after view")
        return response

import time    
class RequestMiddleware:
    def __init__(self,get_response):
        self.get_response = get_response

    def __call__(self,request):
        start_time = time.time()
        response = self.get_response(request)
        end_time = time.time()
        print(f"Time taken to process the request: {end_time - start_time} seconds")
        return response