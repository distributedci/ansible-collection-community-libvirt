Name:           ansible-collection-community-libvirt
Version:        1.3.0
Release:        2.VERS%{?dist}
Summary:        None
License:        UNKNOWN
URL:            https://github.com/ansible-collections/community.libvirt
Source0:        https://galaxy.ansible.com/download/ansible-collection-community-libvirt-%{version}.tar.gz

BuildArch:      noarch
BuildRequires:  ansible-packaging

Requires:       ansible
BuildRequires:  (ansible >= 2.9.10 or ansible-core >= 2.11.0)

%description
%{summary}.


%prep
%autosetup -c %{name}-%{version}-%{release}
find -type f ! -executable -name '*.py' -print -exec sed -i -e '1{\@^#!.*@d}' '{}' +
rm -rf tests .azure-pipelines


%build
%ansible_collection_build


%install
%ansible_collection_install


%files -f %{ansible_collection_filelist}
%license COPYING
%doc README.md

%changelog
* Wed Mar 13 2024 Jorge A Gallegos <jgallego@redhat.com> - 1.3.0-2
- Use ansible-galaxy RPM macros

* Tue Mar 12 2024 Frederic Lepied <flepied@redhat.com> 1.3.0-1
- New Upstream release

* Sat Aug 27 2022 Frederic Lepied <flepied@redhat.com> 1.2.0-1
- New Upstream release

* Thu Apr 21 2022 Bill Peck <bpeck@redhat.com> - 1.0.2-1
- Initial package
