Name:           perl-SUPER
Version:        1.20190531
Release:        1%{?dist}
Summary:        Sane superclass method dispatcher
Summary(ru):    Корректный диспетчер методов суперкласса

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/SUPER
Source0:        https://cpan.metacpan.org/authors/id/C/CH/CHROMATIC/SUPER-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(Scalar::Util) >= 1.20
BuildRequires:  perl(Sub::Identify) >= 0.03

Requires:       perl(Scalar::Util) >= 1.20
Requires:       perl(Sub::Identify) >= 0.03

%{?perl_default_filter}

%description
When subclassing, it is sometimes necessary to dispatch to a superclass
implementation conditionally or temporarily. This module provides a cleaner,
more convenient way for class methods to access their ancestors'
implementations.

%description -l ru
При наследовании иногда требуется условно или временно передать управление
реализации суперкласса. Этот модуль предоставляет более чистый и удобный способ
для методов класса обращаться к реализации предков.

%prep
%autosetup -n SUPER-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor

%make_build

%install
make pure_install DESTDIR=%{buildroot}

find %{buildroot} -type f -name perllocal.pod -delete
find %{buildroot} -type f -name .packlist -delete
find %{buildroot} -type f -name '*.bs' -size 0 -delete

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%check
%make_build test

%files -f %{name}.files
%license LICENSE
%doc Changes README

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 1.20190531-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
