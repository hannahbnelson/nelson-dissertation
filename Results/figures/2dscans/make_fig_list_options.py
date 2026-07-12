import os
import argparse
import fnmatch

def generate_latex_includes():
    # Set up command line arguments
    parser = argparse.ArgumentParser(description="Generate multi-page LaTeX \includegraphics tags.")
    parser.add_argument("prefix", type=str, help="The prefix directory path (e.g., 'unblind')")
    parser.add_argument("-p", "--pattern", type=str, default="*", 
                        help="Filename pattern to match (e.g., '*less10.pdf'). Defaults to all files.")
    parser.add_argument("-c", "--caption", type=str, default="All plots matching pattern",
                        help="The base text for the LaTeX figure captions.")
    
    args = parser.parse_args()

    # Get all files in the current working directory
    files = [f for f in os.listdir('.') if os.path.isfile(f)]
    
    # Filter files based on the provided pattern
    filtered_files = fnmatch.filter(files, args.pattern)
    filtered_files.sort()

    # Configuration: how many images per page block (3 rows of 3)
    IMAGES_PER_PAGE = 9 
    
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
            
        # 2. Print just the image
        latex_path = os.path.join(args.prefix, filename).replace('\\', '/')
        print(f"    \\includegraphics[width=0.3\\columnwidth]{{{latex_path}}}")
        
        # Add a code line break after every 3rd image to keep things organized
        if (i + 1) % 3 == 0:
            print("")

        # 3. Close the figure block for this page
        if is_last_on_page:
            if is_absolute_final_page:
                # The absolute final page gets the master caption and the anchor label
                print(f"    \\caption{{{args.caption} (complete).}}")
                print("    \\label{fig:my_massive_plots}")
            else:
                # Intermediate pages get a "continued" label with an empty [] to save the counters
                print(f"    \\caption[]{{{args.caption} (continued from previous page).}}")
            
            print("\\end{figure}\n")

if __name__ == "__main__":
    generate_latex_includes()
