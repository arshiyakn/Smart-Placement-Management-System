from django.test import TestCase
from django.contrib.auth.models import User
from datetime import date
from .models import Application, Company, Job, Student


class StudentRegistrationTests(TestCase):
    def test_registration_uses_submitted_password(self):
        response = self.client.post('/student/', {
            'name': 'Test Student',
            'email': 'student@example.com',
            'password': 'ChosenPass123!',
            'phone': '1234567890',
            'branch': 'Computer Science',
            'cgpa': '8.5',
            'skills': 'Python',
        })

        self.assertRedirects(response, '/login/')
        user = User.objects.get(username='student@example.com')
        self.assertTrue(user.check_password('ChosenPass123!'))

    def test_registration_form_includes_required_password(self):
        response = self.client.get('/student/')

        self.assertContains(response, 'type="password" name="password"')
        self.assertContains(response, 'name="password" class="form-control mb-2" placeholder="Password" required')

    def test_registration_rejects_missing_cgpa_without_creating_user(self):
        response = self.client.post('/student/', {
            'name': 'Test Student',
            'email': 'student@example.com',
            'password': 'ChosenPass123!',
            'phone': '1234567890',
            'branch': 'Computer Science',
            'cgpa': '',
            'skills': 'Python',
        })

        self.assertContains(response, 'Please fill in all required fields')
        self.assertFalse(User.objects.filter(username='student@example.com').exists())

    def test_registration_rejects_non_numeric_cgpa(self):
        response = self.client.post('/student/', {
            'name': 'Test Student',
            'email': 'student@example.com',
            'password': 'ChosenPass123!',
            'phone': '1234567890',
            'branch': 'Computer Science',
            'cgpa': 'not-a-number',
            'skills': 'Python',
        })

        self.assertContains(response, 'Enter a valid CGPA')
        self.assertFalse(User.objects.filter(username='student@example.com').exists())


class JobApplicationTests(TestCase):
    def setUp(self):
        user = User.objects.create_user(username='student@example.com', password='ChosenPass123!')
        self.student = Student.objects.create(
            user=user,
            name='Test Student',
            email='student@example.com',
            phone='1234567890',
            branch='Computer Science',
            cgpa=8.5,
            skills='Python',
        )
        company = Company.objects.create(
            name='Demo Company',
            email='careers@example.com',
            location='Remote',
            description='Test employer',
        )
        self.job = Job.objects.create(
            company=company,
            title='Junior Developer',
            description='Test role',
            eligibility_cgpa=7.0,
            skills_required='Python',
            deadline=date(2027, 12, 31),
        )
        self.client.force_login(user)

    def test_apply_shows_applied_confirmation(self):
        response = self.client.get(f'/apply/{self.job.id}/', follow=True)

        self.assertContains(response, 'Your application status is Applied.')
        self.assertEqual(Application.objects.get(student=self.student, job=self.job).status, 'Applied')

    def test_duplicate_application_shows_already_applied_message(self):
        Application.objects.create(student=self.student, job=self.job)

        response = self.client.get(f'/apply/{self.job.id}/', follow=True)

        self.assertContains(response, 'You have already applied for this job.')
        self.assertEqual(Application.objects.filter(student=self.student, job=self.job).count(), 1)
