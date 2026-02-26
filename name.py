import fnmatch
import os
import zipfile

search_dir = "Y:\BWLog"
bus_num = "6512"
search_item = "BWLog0" + bus_num + "*"

find_object = "Operator_ID"
# find_object = "Moved"

times_found = 0


def main():
    # get list of filess
    files = os.listdir(search_dir)
    filter = search_item
    ls = fnmatch.filter(files, filter)

    # print list of files
    print("\nSearching these ", len(ls), " files ", ls, " for ", find_object)

    # go through each file and put in dataframe
    file_count = 1
    for each in ls:
        times_found = 0
        print("\nProcessing: ", each, ": File ", file_count, " out of ", len(ls))

        # each one is a zip so we need to unzip them

        try:  # (each try must have a corresponding "except". this is to catch errors)
            z = zipfile.ZipFile(search_dir + "\\" + each, "r")
            zinfo = z.namelist()

            # open zip file for processing
            for name in zinfo:
                index = 0
                same_count = 0
                try:
                    with z.open(name) as f1:
                        size_in_bytes = os.path.getsize(search_dir + "\\" + each)
                        print("     Size on disk is: {size_in_bytes} bytes")
                        input("     Hit enter to search file.")

                        for line in f1:
                            # convert bytes to string
                            StringVariable = line.decode('UTF-8', 'ignore')
                            # split StringVariable
                            content = StringVariable.split(",")

                            # check speed of bus
                            try:
                                if content[16]:
                                    if int(content[15]) > 100:
                                        print("\n     For interest... speed (fps)=", content[15])
                                        kph = int(content[15]) * 1.09728
                                        print("     Which is ", kph, " Kph.")
                                        print("also things like lat: ", content[3], " and lon: ", content[4])
                                        print(content)
                            except:
                                pass  # do nothing !!!

                            for all in content:
                                if find_object in all:
                                    print("\n\nFound \"", find_object, "\" in this line:")
                                    input(content)
                                    times_found += 1



                except Exception as e:
                    print("1. File not processed, error opening: ", f1)
                    print(f"A general error occurred: {e}")
                    input(f1)


        except Exception as e:
            print("1. File not processed, error opening: ", each)
            print(f"A general error occurred: {e}")
            input(each)

        print("    ", find_object, " was found ", times_found, " times in ", each, " !!.\n\n")
        file_count += 1

if __name__ == '__main__':
    main()
