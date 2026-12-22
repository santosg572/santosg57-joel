#!/bin/bash


pati=$(ls -1 bids_psyres | grep sub)

#echo $pati

for ss in $pati
do
   pat="bids_psyres/$ss"
#   echo $pat
  if [ -d "$pat/anat" ]
  then
    echo "El directorio existe."
    dd=$(ls -1 $pat/anat/*rec-defaced_T1w.nii.gz)
    echo $dd
#    python lee_fil_anat_inform.py $dd >> anat.txt
     python lee_fil_anat_graf.py $dd
  else
    echo "----------------------El directorio no existe."
  fi
done
