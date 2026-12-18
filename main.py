import re


text_ = r"""

# ballserver for PES 2017 sider
# ball-to-competition (tournament) assignment map
# format: tournament_ID, ball_path, optional_finals_ball_path, optional_winter_ball_path # optional comment, paths are always relative to ball-server folder
# e.g. 0, My Exhibition Mode Ball,,   -> comma behind ball_path is mandatory, even if you do not specify 3rd or 4th parameter (specific balls for final match or winter match)
#      39, EPL\My EPL Default Ball,,  -> subfolders are supported too
#      13, CL\My Regular CL Ball, CL\My CL Ball For Final, CL\My CL Ball For Winter Season   -> another balls will be used in final match or durin winter-season matches

#exhibition
0, Puma Stellar Nitro Ultimate EPL 26-27, , Puma Stellar Nitro Acceleration EPL 26-27 Hi-Vis     # exhibition: EPL summer ball normally, EPL winter ball in winter

0, Puma Stellar Nitro Ultimate EPL 26-27, , Puma Stellar Nitro Acceleration EPL 26-27 Hi-Vis     # exhibition: EPL summer ball normally, EPL winter ball in winter
  												
#EPL
39, Puma Stellar Nitro Ultimate EPL 26-27,, Puma Stellar Nitro Acceleration EPL 26-27 Hi-Vis                      # for EPL matches, no finals ball, for EPL winter matches	
101, Mitre Ultimax Pro Community Shield 26,,                                                                      # for FA Community Shield matches, no finals ball, no winter ball
84, Mitre Ultimax Pro FA Cup 26-27, Mitre Ultimax Pro FA Cup 26-27, Mitre Ultimax Pro FA Cup 26-27 Hi-Vis         # for FA Cup matches, for the FA Cup final, for FA Cup winter matches									


"""

# match = re.search('Puma Stellar Nitro Ultimate EPL 26-27', text)
#
# if match is not None:
#     new_text = re.sub('Puma Stellar Nitro Ultimate EPL 26-27', 'new', text)
#
#




# text = "Python Python3 Pythonista"
#
# result = re.findall(r"Python\d*", text)
#
# print(result)


text = "Python3 Programming"
result = re.findall(r'[a-zA-Z]', text)
print(result)