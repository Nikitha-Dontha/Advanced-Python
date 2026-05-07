# This is an example of single level inheritance

class companyinfo:

    name = 'Google'
    location = 'California'
    postalcode = '6379AA4'

    @classmethod
    def displayserviceinfo(cls):
        print(f'Welcome to Self Service Portal!!')


class employeeinfo(companyinfo):

    role = 'Senior Data Engineer'
    dept = 'DATA'

    def __init__(self, employer_name):
        self.employer_name = employer_name

    def displayempname(self):
        print(f'Hello {self.employer_name}...')

    @classmethod
    def displayprofileinfo(cls):
        print(f'Your Employee position details are role : {cls.role} and department : {cls.dept}')
        print(f'Company details are: {cls.name}, located in {cls.location}, postalcode is {cls.postalcode}')



emp = employeeinfo(employer_name='Nikitha')
emp.displayserviceinfo()
emp.displayempname()
emp.displayprofileinfo()
