Name:           ansible-collection-community-libvirt
Version:        1.3.0
Release:        1.VERS%{?dist}
Summary:        None
License:        UNKNOWN
URL:            https://github.com/ansible-collections/community.libvirt
Source0:        https://galaxy.ansible.com/download/ansible-collection-community-libvirt-%{version}.tar.gz
BuildArch:      noarch
Requires:       ansible
BuildRequires:  (ansible >= 2.9.10 or ansible-core >= 2.11.0)

%description
None

%prep
%autosetup -c ansible-collection-community-libvirt-%{version}-%{release}
rm -rf tests .azure-pipelines

%build
rm -f *.tar.gz
ansible-galaxy collection build

%install
install -d -m 0755 %{buildroot}/%{_datadir}/ansible/collections
ansible-galaxy collection install *.tar.gz -p %{buildroot}/%{_datadir}/ansible/collections

%files
%license COPYING
%doc README.md
%{_datadir}/ansible/collections/ansible_collections/community/libvirt/

%changelog
* Tue Mar 12 2024 Frederic Lepied <flepied@redhat.com> 1.3.0-1
- New Upstream release

* Sat Aug 27 2022 Frederic Lepied <flepied@redhat.com> 1.2.0-1
- New Upstream release

* Thu Apr 21 2022 Bill Peck <bpeck@redhat.com> - 1.0.2-1
- Initial package
