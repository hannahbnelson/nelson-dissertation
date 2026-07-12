# Dissertation Notes 

The sections that have unblinded work have been edited such that the default file included in the document does not contain unblinded content. The original files with the unblinded tables/figures/dicussion are labeled "UNBLIND_*". For example, `EventSelection/UNBLIND_EventSelection.tex` includes the table of event yields that includes data, whereas the corresponding table in `EventSelection/EventSelection.tex` only includes MC event yields. The majority of the Results is removed in `Results/Results.tex` - this version only includes the asimov limits and the asimov impact plot discussion. The full chapter, `Results/UNBLIND_Results.tex` includes all of the observed results, 2D scans, and discussion of systematic uncertainties. 

A few chapters/sections are completely commented out since they inherently contain unblinded data. They have just been commented out of `thesis.tex` so that they don't show up in the compiled PDF. 
- Conclusion
- Appendix: 2D Scans
- Appendix: Impacts of Uncertainties

# Additional Files 
There are to `tar.gz` files: `export_asimov.tar.gz` and `export_unblind.tar.gz`. 
These are the exported directories of when I ran combine for the asimov and unblinded results. So, these directories contain all of the results of combine, some of which are not in the document (e.g. all of the additional impact plots, etc.)