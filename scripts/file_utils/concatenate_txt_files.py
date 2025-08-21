import os

def concatenate_txt_files(folder_path, output_file):
    # List all files in the folder
    files = os.listdir(folder_path)
    
    # Filter for txt files
    txt_files = [file for file in files if file.endswith('.txt')]
    
    with open(output_file, 'w') as outfile:
        for i, txt_file in enumerate(txt_files):
            with open(os.path.join(folder_path, txt_file), 'r') as infile:
                # Read content of txt file and write to the output file
                outfile.write(infile.read())
                
                # Unless it's the last file, append a newline to separate contents
                if i < len(txt_files) - 1:
                    outfile.write('\n\n')
    
    print(f"All .txt files in {folder_path} have been concatenated into {output_file}.")

# Example usage
folder_path = './'  # Change this to your folder's path
output_file = 'concatenated_output.txt'  # Name of the output file
concatenate_txt_files(folder_path, output_file)
