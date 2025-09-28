# call import functon from console gfx
from console_gfx import ConsoleGfx

image_data = None


# translates data (RLE or raw) a hexadecimal string (without delimiters)
def to_hex_string(data):
    return ''.join([hex(x)[2:] for x in data])


# returns number of runs of data in an image data set; double this result for length of encoded (RLE) list.
def count_runs(flat_data):
    # set count variables to 0
    i = 0
    loop_count = 0
    # loop for counter
    while i < len(flat_data):
        run_count = i + 1
        count = 1
        # dynamic loop
        while run_count < len(flat_data) and flat_data[i] == flat_data[run_count] and count < 15:
            run_count += 1
            count += 1
        i = run_count
        loop_count += 1
    # return count
    return loop_count


# returns encoding (in RLE) of the raw data passed in; used to generate RLE representation of a data.
def encode_rle(flat_data):
    # set variable
    encode_lst = []
    i = 0
    # while loop for count
    while i < len(flat_data):
        run_count = i + 1
        count = 1
        while run_count < len(flat_data) and flat_data[i] == flat_data[run_count] and count < 15:
            run_count += 1
            count += 1
        encode_lst.append(count)
        encode_lst.append(flat_data[i])
        i = run_count
    return encode_lst


# returns decompressed size RLE data; used to generate flat data from RLE encoding. (Counterpart to #2)
def get_decoded_length(rle_data):
    # set variable
    decoded_length = 0
    # iterate through range
    for i in range(0, len(rle_data), 2):
        decoded_length += rle_data[i]
    return decoded_length


# returns the decoded data set from RLE encoded data. This decompresses RLE data for use. (Inverse of #3)
def decode_rle(rle_data):
    # set variables
    decoded_data = []
    # iterate through and set variables
    for i in range(0, len(rle_data), 2):
        run_length = rle_data[i]
        pixel_value = rle_data[i + 1]
        decoded_data.extend([pixel_value] * run_length)
    # return results
    return decoded_data


# translates a string in hexadecimal format into byte data (can be raw or RLE). (Inverse of #1)
def string_to_data(data_string):
    # convert the string to a list of characters
    data = list(data_string)
    # loop through each character, converting it to a numerical value
    i = 0
    while i < len(data):
        # convert hex to int, 16 for data[i] in hex
        data[i] = int(data[i], 16)
        i = i + 1
    return data


# translates RLE data into a human-readable representation.
def to_rle_string(rle_data):
    # set variable
    rle_string = ''
    # iterate through i
    for i in range(0, len(rle_data), 2):
        # set variables to results of for loop
        run_length = rle_data[i]
        pixel_value = hex(rle_data[i + 1])[2:].upper()
        rle_string += '{}{}:'.format(run_length, pixel_value)
    # return results
    return rle_string.rstrip(':')


# translates a string in human-readable RLE format (with delimiters) into RLE byte data. (Inverse of #7)
def string_to_rle(rle_string):
    # set variables
    rle_data = []
    # split string on :
    parts = rle_string.split(':')
    # parse parts and set variables as the result
    for part in parts:
        run_length = int(part[:-1])
        pixel_value = int(part[-1], 16)
        rle_data.extend([run_length, pixel_value])
    # return results
    return rle_data


# define main function
def main():
    # set image data variable
    global file_name, filename, image_data

    # print welcome and display text, run display image for test image
    print('Welcome to the RLE image encoder!')
    print('Displaying Spectrum Image:')
    ConsoleGfx.display_image(ConsoleGfx.test_rainbow)

    menu = True
    # while loop for menu option, and option selection
    while menu:
        print('RLE Menu')
        print('--------')
        print('0. Exit')
        print('1. Load File')
        print('2. Load Test Image')
        print('3. Read RLE String')
        print('4. Read RLE Hex String')
        print('5. Read Data Hex String')
        print('6. Display Image')
        print('7. Display RLE String')
        print('8. Display Hex RLE Data')
        print('9. Display Hex Flat Data')

        menu_option = input('Select a Menu Option:')

        # menu option functions and corresponding functions
        if menu_option == '1':
            filename = input('Enter name of file to load: ')
            image_data = ConsoleGfx.load_file(filename)
        elif menu_option == '2':
            image_data = ConsoleGfx.test_image
            print('Test image data loaded.')
        elif menu_option == '3':
            rle_string = input('Enter an RLE string to be decoded: ')
            image_data = decode_rle(string_to_rle(rle_string))
        elif menu_option == '4':
            hex_rle_string = input('Enter the hex string holding RLE data: ')
            image_data = decode_rle(string_to_data(hex_rle_string))
        elif menu_option == '5':
            flat_data_string = input('Enter the hex string holding flat data: ')
            image_data = string_to_data(flat_data_string)
        elif menu_option == '6':
            print('Displaying image...')
            ConsoleGfx.display_image(image_data)
        elif menu_option == '7':
            rle_string = to_rle_string(encode_rle(image_data[2:]))
            print('RLE representation:', rle_string)
        elif menu_option == '8':
            hex_rle_data = to_hex_string(encode_rle(image_data[2:]))
            print('RLE hex values:', hex_rle_data)
        elif menu_option == '9':
            flat_data = image_data[2:]
            hex_flat_data = to_hex_string(flat_data)
            print('Flat hex values:', hex_flat_data)
        elif menu_option == '0':
            # print('Exiting...')
            menu = False
            break
        else:
            print('Invalid option. Please select a valid option.')


if __name__ == '__main__':
    main()
