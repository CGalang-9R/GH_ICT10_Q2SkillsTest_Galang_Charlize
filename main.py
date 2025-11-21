from pyscript import display, document

# GLEE
glee_info = {
    'Desc':'A club for those who love singing and harmonizing.',
    'Time':'Monday & Thursday, 3:00-4:30',
    'Location':'Music Room',
    'Coordinator':'Ms. Loyola',
    'Members':38,
    'Category':'Non-academic'
}

def glee(e):
    document.getElementById('output').innerHTML = " "

    glee = f'''
    Glee Club
        Description: {glee_info['Desc']}
        Meeting Time: {glee_info['Time']}
        Location: {glee_info['Location']}
        Coordinator: {glee_info['Members']}
        Category: {glee_info['Category']}
    '''
    display(glee, target='output')


#VOLLEYBALL
VB_info = {
    'Desc':'A club for female volleyball players.',
    'Time':'Tuesday, 3:00-5:00',
    'Location':'Quadrangle or MM Hall',
    'Coordinator':'Mr. Gervacio',
    'Members':30,
    'Category':'Non-academic'
}

def VB(e):
    document.getElementById('output').innerHTML = " "

    VB = f'''
    Volleyball Varisty
        Description: {VB_info['Desc']}
        Meeting Time: {VB_info['Time']}
        Location: {VB_info['Location']}
        Coordinator: {VB_info['Members']}
        Category: {VB_info['Category']}
    '''
    display(VB, target='output')


#BASKETBALL
BB_info = {
    'Desc':'A club for male basketball players.',
    'Time':'Monday, 3:00-5:00',
    'Location':'Quadrangle or MM Hall',
    'Coordinator':'Mr. Amargo',
    'Members':30,
    'Category':'Non-academic'
}

def BB(e):
    document.getElementById('output').innerHTML = " "

    BB = f'''
    Basketball Varsity
        Description: {BB_info['Desc']}
        Meeting Time: {BB_info['Time']}
        Location: {BB_info['Location']}
        Coordinator: {BB_info['Members']}
        Category: {BB_info['Category']}
    '''
    display(BB, target='output')


#MONARCHS
dance_info = {
    'Desc':'A club for hip-hop dancers.',
    'Time':'Monday & Thursday, 3:00-5:00',
    'Location':'Room 501 & 502',
    'Coordinator':'Mr. Marutani',
    'Members':12,
    'Category':'Non-academic'
}
def dance(e):
    document.getElementById('output').innerHTML = " " 

    dance = f'''
    Dance Club/Monarchs
        Description: {dance_info['Desc']}
        Meeting Time: {dance_info['Time']}
        Location: {dance_info['Location']}
        Coordinator: {dance_info['Members']}
        Category: {dance_info['Category']}
    '''
    display(dance, target='output')


#ART
art_info = {
    'Desc':'A club for artists.',
    'Time':'Tuesday & Thursday, 3:00-5:00',
    'Location':'Music Room',
    'Coordinator':'Ms. Suarez',
    'Members':30,
    'Category':'Non-academic'
}
def art(e):
    document.getElementById('output').innerHTML = " " 

    art = f'''
    Art Club
        Description: {art_info['Desc']}
        Meeting Time: {art_info['Time']}
        Location: {art_info['Location']}
        Coordinator: {art_info['Members']}
        Category: {art_info['Category']}
    '''
    display(art, target='output')