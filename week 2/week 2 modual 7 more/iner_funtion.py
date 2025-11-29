def double_decker():
    print('starting the double decker')

    def inner_fun():
        print('inside the inner')
        return 3000
    return inner_fun


def do_someting(work):
    print('work started')
    work()
    print('work ended')


def coding():
    print('coding in python')


def sleepign():
    print('sleeping and dreaming in python')


#print(double_decker())
# print(double_decker()())

do_someting(coding)
do_someting(sleepign)
