from django.test import TestCase, Client
from django.urls import reverse
from unittest.mock import patch, MagicMock
from core.services.github_client import get_contributors

class GitHubEndpointTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.url = reverse('get_valid_users')

    @patch('core.services.github_client.requests.get')
    def test_get_contributors_service(self, mock_get):
        # Mock successful response
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = [
            {'login': 'user1'},
            {'login': 'user2'}
        ]
        mock_response.links = {}
        mock_get.return_value = mock_response

        users = get_contributors('fake_token', 'owner/repo')
        self.assertEqual(users, ['user1', 'user2'])

    @patch('core.views.get_contributors')
    def test_get_valid_users_view_success(self, mock_get_contributors):
        mock_get_contributors.return_value = ['user1', 'user2']
        
        response = self.client.get(self.url, {'token': 'fake_token', 'repo': 'owner/repo'})
        
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {'users': ['user1', 'user2']})

    def test_get_valid_users_view_missing_params(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 400)
        self.assertIn('error', response.json())

    @patch('core.views.get_contributors')
    def test_get_valid_users_view_error(self, mock_get_contributors):
        mock_get_contributors.side_effect = Exception("API Error")
        
        response = self.client.get(self.url, {'token': 'fake_token', 'repo': 'owner/repo'})
        
        self.assertEqual(response.status_code, 500)
        self.assertEqual(response.json(), {'error': 'API Error'})
