#!/bin/bash

echo ""
echo ""
echo " Systeminformation"
echo "===================="
echo ""


echo " System & Kernel"
echo "-----------------"
uname -a


echo ""

echo " Hårdvara"
echo "----------"
lscpu | grep "Model name"

echo ""
echo ""

free -h

echo ""

echo " Online"
echo "--------"
w

echo""

echo " Mappstruktur"
echo "--------------"
tree ~/ 
