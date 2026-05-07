# This is an example of multiple level inheritance

class companyinfo:

    name = 'Google'
    location = 'California'
    postalcode = '6379AA4'
    branchid = '99300'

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


class personalinfoinfo(companyinfo):

    salary = '150,000'
    RRSP_matching = '5%'
    health_benefits = 'Y'
    annual_bonus = '10%'
    bank_account = '83291XXX'


    @classmethod
    def salaryinfo(cls):
        print(f'Your portal id :', cls.branchid)
        print('Please find below information related to your salary and benefits')
        print(f'salary:', cls.salary)
        print(f'RRSP_matching:', cls.RRSP_matching)
        print(f'health_benefits:', cls.health_benefits)
        print(f'annual_bonus:', cls.annual_bonus)
        print(f'bank_account:', cls.bank_account)


emp = employeeinfo(employer_name='Nikitha')
emp.displayserviceinfo()
emp.displayempname()
emp.displayprofileinfo()

per = personalinfoinfo()
per.salaryinfo()

