from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from api.models import Pet
from api.serializers import PetSerializer

class PetViewTest(APITestCase):
    def test_response_is_correct(self):
        pet = Pet.objects.create(
            name="Simba",
            species="Cat",
            age = 3
            
        )
        url = reverse('api:pets') #you give it a name and it gives you the url back
        response = self.client.get(url, format='json') #get the response in json format to check if it is sucessfull or other errors codes.
        self.assertEqual(response.status_code, status.HTTP_200_OK) #test if it is returning the page - 200 sucess
        body = response.json()
        expected = PetSerializer(pet).data
        self.assertEqual(body, [expected])

    def test_create_pet_with_age(self):
        url = reverse('api:pets')

        data = {
            "name": "Nala",
            "species": "Dog",
            "age": 5
        }

        response = self.client.post(url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['age'], 5)
        self.assertTrue(Pet.objects.filter(name="Nala").exists())    
                    
class HealthViewTest(APITestCase):
    def test_response_is_correct(self):
        url = reverse('api:health') #you give it a name and it gives you the url back
        response = self.client.get(url, format='json') #get the response in json format to check if it is sucessfull or other errors codes.
        self.assertEqual(response.status_code, status.HTTP_200_OK) #test if it is returning the page - 200 sucess
        body = response.json()
        self.assertEqual(body['status'], 'okay')

