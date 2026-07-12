import os
import argparse
import fnmatch

def generate_latex_includes():
    parser = argparse.ArgumentParser(description="Generate LaTeX \includegraphics tags for files in the current directory.")
    parser.add_argument("prefix", type=str, help="The prefix directory path")
    parser.add_argument("-p", "--pattern", type=str, default="*", help="Filename pattern to match (e.g., '*less10.pdf'). Defaults to all files.")


    args = parser.parse_args()
    files = [f for f in os.listdir('.') if os.path.isfile(f)]

    filtered_files = fnmatch.filter(files, args.pattern)
    filtered_files.sort()

    print(f"\n% --- Generated LaTeX Code (Prefix: {args.prefix}, Pattern: {args.pattern}) ---\n")

    # for filename in filtered_files:
        # Skip the script itself if it accidentally matches the pattern
        # if filename == os.path.basename(__file__):
            # continue
            
        # Standardize path separators to forward slashes for LaTeX
        # latex_path = os.path.join(args.prefix, filename).replace('\\', '/')
        
        # Print the exact LaTeX command
        # print(f"    \includegraphics[width=0.3\columnwidth]{{{latex_path}}}")

    # Configuration: how many images per page block (3 rows of 3)
    IMAGES_PER_PAGE = 12
    
    print(f"\n% --- Copy everything below this line ---\n")
    
    for i, filename in enumerate(filtered_files):
        is_first_on_page = (i % IMAGES_PER_PAGE == 0)
        is_last_on_page = ((i + 1) % IMAGES_PER_PAGE == 0) or (i == len(filtered_files) - 1)
        is_absolute_final_page = (i == len(filtered_files) - 1)
        
        # 1. Open a new figure environment for the page
        if is_first_on_page:
            print("\\begin{figure}[htbp]")
            if i > 0:
                print("    \\ContinuedFloat % Tells subfig this belongs to the same figure number")
            print("    \\centering")
            
        # 2. Print just the image (no \subfloat wrapper = no (a), (b) labels)
        latex_path = os.path.join(args.prefix, filename).replace('\\', '/')
        print(f"    \\includegraphics[width=0.3\\columnwidth]{{{latex_path}}}")
        
        # Add a code line break after every 3rd image to keep things organized
        if (i + 1) % 3 == 0:
            print("")

        # 3. Close the figure block for this page
        if is_last_on_page:
            if is_absolute_final_page:
                # The absolute final page gets the master caption and the anchor label
                print("    \\caption{All plots matching pattern (complete).}")
                print("    \\label{fig:my_massive_plots}")
            else:
                # Intermediate pages get a "continued" label with an empty [] to save the counters
                print("    \\caption[]{All plots matching pattern (continued from previous page).}")
            
            print("\\end{figure}\n") 

if __name__ == "__main__":
    generate_latex_includes()

