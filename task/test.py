import base64
from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from .models import Task

class TaskAPITestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.credentials = base64.b64encode(b'user:password').decode('utf-8')
        self.client.credentials(HTTP_AUTHORIZATION=f'Basic {self.credentials}')
        
        self.task_data = {
            'title': 'Test Task',
            'description': 'Test Description',
            'completed': False
        }
        self.task = Task.objects.create(**self.task_data)
    
    def test_get_tasks(self):
        response = self.client.get(reverse('task-list'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    def test_create_task(self):
        response = self.client.post(reverse('task-list'), self.task_data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
    
    def test_get_single_task(self):
        response = self.client.get(reverse('task-detail', args=[self.task.id]))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    def test_update_task(self):
        updated_data = {'title': 'Updated Task'}
        response = self.client.put(reverse('task-detail', args=[self.task.id]), updated_data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    def test_delete_task(self):
        response = self.client.delete(reverse('task-detail', args=[self.task.id]))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    def test_unauthorized_access(self):
        self.client.credentials()  
        response = self.client.get(reverse('task-list'))
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_invalid_credentials(self): 
       invalid_credentials = base64.b64encode(b'user:wrongpassword').decode('utf-8')
       self.client.credentials(HTTP_AUTHORIZATION=f'Basic {invalid_credentials}')
       response = self.client.get(reverse('task-list'))
       self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)