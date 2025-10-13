
import re
# hand = open('mbox-short.txt')
# for line in hand:
#       line = line.rstrip()
# #       if re.search('over', line):

#       print(line)hand = open('mbox-short.txt')
# for line in hand:
#       line = line.rstrip()
#       if line.find('over:') >=0:
#         print(line)
#====================================

hand = open('mbox-short.txt')
for line in hand:
      line = line.rstrip()
      if line.startswith('over'):#print every line startwith over

        print(line)
        #https://www.py4e.com/lessons dr.chucks

        # output print every line contain from
        # A regular expression in python (often shortened
        #                       You can think of it as a powerful search filter for text. to regex or regexp)
