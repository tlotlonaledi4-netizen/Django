from django.test import Client, TestCase
from django.urls import reverse

from .models import Issue


class IssueAppTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_home_page_renders(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'FixMyStreet')

    def test_about_and_contact_pages(self):
        response = self.client.get(reverse('about'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Human Computer Interaction analysis')

        response = self.client.get(reverse('contact'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Support centre')

    def test_report_issue_page_get(self):
        response = self.client.get(reverse('report_issue'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Report a street problem in your area')

    def test_submit_report_creates_issue(self):
        form_data = {
            'title': 'Broken streetlight',
            'description': 'The streetlight on Main Street is not working.',
            'location': 'Main Street, corner of 5th',
            'category': 'streetlight',
        }
        response = self.client.post(reverse('report_issue'), data=form_data)
        self.assertEqual(Issue.objects.count(), 1)
        issue = Issue.objects.first()
        self.assertEqual(issue.title, 'Broken streetlight')
        self.assertRedirects(response, reverse('issue_detail', args=[issue.id]))

    def test_issue_list_and_detail_pages(self):
        issue = Issue.objects.create(
            title='Water leak',
            description='Water pipe leak at the park entrance.',
            location='Park entrance',
            category='water_leak',
            status='reported',
        )

        list_response = self.client.get(reverse('issue_list'))
        self.assertEqual(list_response.status_code, 200)
        self.assertContains(list_response, issue.title)

        detail_response = self.client.get(reverse('issue_detail', args=[issue.id]))
        self.assertEqual(detail_response.status_code, 200)
        self.assertContains(detail_response, issue.description)
        self.assertContains(detail_response, 'Progress tracker')
