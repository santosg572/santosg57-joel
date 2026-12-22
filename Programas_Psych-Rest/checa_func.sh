#!/bin/bash

pp='/Users/leopoldogonzalez/Joel_datos/Psych-Rest'

pati=$(ls -1 $pp/bids_psyres | grep sub)

#echo $pati

for ss in $pati
do
   pat="$pp/bids_psyres/$ss"
#   echo $pat
  if [ -d "$pat/func" ]
  then
    echo "El directorio existe."
    dd=$(ls -1 $pat/func/*rest_run*nii.gz)
#    echo $ss $dd >> func.txt
     echo $dd
     python lee_fil_func_inform.py $dd >> func_infor.txt
#     python lee_fil_anat_graf.py $dd
  else
    echo "----------------------El directorio no existe."
  fi
done
