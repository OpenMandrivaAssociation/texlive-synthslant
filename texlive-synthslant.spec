%global tl_name synthslant
%global tl_revision 76662

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.2
Release:	%{tl_revision}.1
Summary:	Synthetically slant text
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/synthslant
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/synthslant.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/synthslant.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/synthslant.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package allows to slant ("shear") short pieces of text to the left
or to the right by an arbitrary angle, thus creating for example "fake
italics" or upright italics. Several back-ends that do the actual
shearing are supported, though currently the pdfLaTeX back-end works
best concerning output quality and processing speed.

