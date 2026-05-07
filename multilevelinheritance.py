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
    employeeid = 193891293

    def __init__(self, employer_name):
        self.employer_name = employer_name

    def displayempname(self):
        print(f'Hello {self.employer_name}...')

    @classmethod
    def displayprofileinfo(cls):
        print(f'Your Employee position details are role : {cls.role} and department : {cls.dept}')
        print(f'Company details are: {cls.name}, located in {cls.location}, postalcode is {cls.postalcode}')


class personalinfoinfo(employeeinfo):

    salary = '150,000'
    RRSP_matching = '5%'
    health_benefits = 'Y'
    annual_bonus = '10%'
    bank_account = '83291XXX'


    def __int__(self):
        self.companyinfo.branchid = branchid
        self.employeeinfo.employeeid = employeeid
        self.employeeinfo.role = role
        self.employeeinfo.employer_name = employer_name

    def generalinfo(self):
        print("Hello Portal!!, Please find following details:", self.employer_name)
        print("branchid:", self.branchid)
        print("Your employeeid:", self.employeeid)
        print("Your role:", self.role)



    @classmethod
    def salaryinfo(cls):
        print(f'Your portal id :', cls.branchid)
        print('Please find below information related to your salary and benefits:')
        print(f'salary:', cls.salary)
        print(f'RRSP_matching:', cls.RRSP_matching)
        print(f'health_benefits:', cls.health_benefits)
        print(f'annual_bonus:', cls.annual_bonus)
        print(f'bank_account:', cls.bank_account)


per = personalinfoinfo('Nikitha')
# per.generalinfo()
# per.salaryinfo()


