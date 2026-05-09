##########################
#### MINI-EXERCISE #3 ####
#### Complete the questions below on dictionaries and files. ####

# Practice Questions for Dictionaries
'''
Refer to the birthday dictionary exercise handout posted for Week 7: Wednesday.
Complete the following functions related to such a dictionary. The first one
is already completed for you as an example, for reference. Your task is to
complete invert_bdm and most_total.
'''

def most_covered(bdm):
    '''(dict of {str: dict of {int: list of str}}) -> str

    bdm is a birthday month dictionary with at least one key. Return
    the name of the month that is most "covered" in the dictionary.
    I.e., the month with the most UNIQUE days on which someone has a birthday. If
    there is a tie, return any month with that maximum coverage.

    >>> d = {"Jan": {1: ["Steve"], 5: ["Bob"], 31: ["Ron"]},
    "Aug": {1: ["Jim", "Tim"], 24: ["Sadia", "Tony"]}}
    >>> most_covered_alt(d)
    'Jan'
    '''

    most_coverage = 0
    best_month = ''

    for month in bdm:
    
        new_coverage = len(bdm[month])
    
        if new_coverage > most_coverage:
            most_coverage = new_coverage
            best_month = month

    return best_month

def invert_bdm(bdm):
    '''(dict of {str:dict of {int:list of str}}) ->
    dict of {str:list of [str, int]}

    Given bdm, a birthday month dictionary, return the equivalent birthday
    dictionary where keys are birthmonths and values are dictionaries that
    have keys as dates and values as list of names with people whose
    birthday is on that date.

    See section 1.2 of the related handout for more information.

    >>> d = {"Jan": {1: ["Steve"], 5: ["Bob"]},
    "Aug": {24: ["Sadia", "Tony"]}}
    >>> d2 = invert_bdm(d)
    >>> {"Steve": ["Jan", 1], "Bob": ["Jan", 5],
    "Tony": ["Aug", 24], "Sadia": ["Aug", 24]}
    '''

    dates = {}
    months = d.keys()
    for month in months:
        dates_dic = d[month]
        for date in dates_dic.keys():
            for person in dates_dic[date]:
                dates[person] = [month, date]
    return dates
        

def most_total(bdm):
    '''(dict of {str: dict of {int: list of str}}) -> str

    bdm is a birthday month dictionary with at least one key. Return
    the name of the month with the most total days on which someone
    has a birthday. If there is a tie, return any month with that maximum.

    >>> d = {"Jan": {1: ["Steve"], 5: ["Bob"], 31: ["Ron"]},
    "Aug": {1: ["Jim", "Tim"], 24: ["Sadia", "Tony"]}}
    >>> most_total(d)
    'Aug'
    '''

    mon = ''
    hrgh = 0
    for mon in bdm:
        for num in bdm[mon]:
            if len(bdm[mon][num]) > hrgh:
                title = mon

    return title



# Practice Questions for Files (and dictionaries)
'''
Q:
Let's say we have files that keep track of a list of favourite songs in a file
with title, singer and release year listed on one line for each song
(see songs.txt as an example of such a file).

Complete the functions below which take in filenames of files that are
formatted just like songs.txt is.

Note:
The functions below take in an str filename, not the actual file object.
So, remember to open the file before reading it and close it appropriately.
'''

def contains_song(title: str, filename: str) -> bool:
    '''
    Return True iff title (the name of a song as a string) is included in the
    file with of the given filename.
    '''
    
    O = open(filename, 'r')
    filename.readline()
    for line in O:
        if title in line:
            x = True
    return x


    


def find_favourite_artist(filename: str) -> str:
    '''
    Return the name of the artist that occurs most frequently in the song file
    of the given filename. If there are more than one artists that occur most
    frequently, just return any of them.

    Note: Feel free to create helper functions for this if you need to.

    Hint: You may want to use the "sorted" function.
    '''
    line_read = filename.readline()
    d={}
    while line_read:
        l = line.split(',')
        name = l[1]
        if name in d:
            d[name] = 1
        else:
            d[name] += 1
        line = filename.readline()

    return max(d, key=d.get)
        
            
        
            
        
        
    
        


if __name__ == "__main__":
    # Lines to test out the files practice problems; feel free to add more
    print(contains_song("Airplanes", "songs.txt"))
    print(contains_song("California Girls", "songs.txt"))

    print(find_favourite_artist("songs.txt"))

