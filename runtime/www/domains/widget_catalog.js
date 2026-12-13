/* Trusted first-party catalog UI. Package metadata is text, never markup/assets. */
(function (global) {
  'use strict';
  const tr = (s) => (typeof t === 'function' ? t(s) : s);
  const paths = Object.freeze({status:'/api/widgets/local/catalog', rescan:'/api/widgets/local/rescan', open:'/api/widgets/local/open-folder'});
  const phases = new Set(['NOT_STARTED','SCANNING','SCAN_DELAYED','FAILED','COMPLETE','CLOSED']);
  const packageStates = Object.freeze({
    VALIDATED_PREVIEW:'Locally validated preview', PACKAGE_REJECTED:'Package rejected',
    UNSAFE_NAME:'Filename refused', UNSAFE_ENTRY:'File type refused', FILE_CHANGED:'File changed during scan',
    FILE_UNAVAILABLE:'File could not be read', PACKAGE_TOO_LARGE:'Package exceeds size limit',
    SOURCE_NAME_CONFLICT:'Filename conflicts with another entry', DUPLICATE_COPY:'Duplicate package copy',
    VERSION_CONFLICT:'Conflicting content for this version', INSPECTION_FAILED:'Package check failed'
  });
  const folderStates = Object.freeze({
    FOLDER_MISSING:'Widgets folder was not found. Use Open Widgets folder to request it.',
    FOLDER_UNSAFE:'Widgets folder is not an ordinary local folder. Folder discovery was refused.',
    FOLDER_UNAVAILABLE:'Widgets folder could not be read.', FOLDER_CHANGED:'Folder changed during the scan. Rescan to check again.',
    ENTRY_LIMIT:'Folder has too many entries. No complete catalog is available.',
    PACKAGE_LIMIT:'Folder has too many ZIP packages. No complete catalog is available.',
    BYTE_LIMIT:'Package bytes exceed the scan limit. No complete catalog is available.'
  });
  function mount({root, document, request, advanced=false, onLoadedWidgets, onOpenMonitor, onReceiverReport, selectedTarget=null, schedule=global.setTimeout, cancel=global.clearTimeout}) {
    let closed=false, pending=false, epoch=0, timer=null, observation=null, error='', actionResult='';
    const node=(tag,text,cls)=>{const value=document.createElement(tag);if(text!==undefined)value.textContent=text;if(cls)value.className=cls;return value;};
    root.replaceChildren();
    root.appendChild(node('h2',tr('WIDGET MANAGER'),'page-head'));
    const packagesPanel=node('div',undefined,'panel');
    const packagesBody=node('div',undefined,'panel-body');
    packagesPanel.appendChild(packagesBody);root.appendChild(packagesPanel);
    const actions=node('div',undefined,'toolbar');packagesBody.appendChild(actions);
    const rescan=node('button',tr('Scan for widgets'),'secondary');rescan.type='button';actions.appendChild(rescan);
    const open=node('button',tr('Open Widgets folder'),'secondary');open.type='button';actions.appendChild(open);
    const packageStatus=node('p');packageStatus.setAttribute('role','status');packagesBody.appendChild(packageStatus);
    const packageTable=node('table');
    packageTable.style.tableLayout='fixed';
    function packageHeader(versionLabel){
      const header=node('thead'),row=node('tr');
      for(const label of ['Name',versionLabel,'Status','']){
        const cell=node('th',label?tr(label):label);cell.setAttribute('scope','col');
        if(!label)cell.setAttribute('aria-label','Widget actions');
        row.appendChild(cell);
      }
      header.appendChild(row);
      return header;
    }
    packageTable.appendChild(packageHeader('Package version'));
    const packageRows=node('tbody');packageTable.appendChild(packageRows);packagesBody.appendChild(packageTable);
    const result=node('p');result.setAttribute('role','status');packagesBody.appendChild(result);
    const details=node('details',undefined,'panel');
    details.appendChild(node('summary','Package validation details','panel-title'));
    const body=node('div',undefined,'panel-body');details.appendChild(body);
    if(advanced)root.appendChild(details);
    const status=node('p');status.setAttribute('role','status');status.setAttribute('aria-live','polite');body.appendChild(status);
    const time=node('p',undefined,'muted');body.appendChild(time);
    const table=node('table');table.style.tableLayout='fixed';const header=node('thead');const heading=node('tr');
    for(const label of ['Package','Version','File','Package check']){const column=node('th',tr(label));column.setAttribute('scope','col');heading.appendChild(column);}
    header.appendChild(heading);table.appendChild(header);const rows=node('tbody');table.appendChild(rows);body.appendChild(table);
    body.appendChild(node('p','Publisher identity and receiver installation have not been verified.','notice'));
    const sources={library:'Widgets library', downloads:'Downloads',
      application:'AC / AC+ folder',application_widgets:'AC / AC+ Widgets folder'};
    const titles={tracker:'Tracker',picker:'Picker',netrunner:'NetRunner',mapster:'Mapster'};
    function packageRow(name, build, state, entries, filename, destination=packageRows){
      const row=node('tr');
      if(destination===packageRows&&filename)row.title=filename;
      row.appendChild(node('td',name));
      row.appendChild(node('td',build));
      const stateClass=destination===receiverRows?{Loaded:'good',Unloaded:'bad',Imported:'muted'}[state.split(' · ',1)[0]]:undefined;
      row.appendChild(node('td',tr(state),stateClass));
      const actions=node('td',undefined,'widget-package-actions');row.appendChild(actions);
      if(destination===desktopRows){
        for(const entry of entries){
          const button=node('button',tr(entry.label),'secondary');button.type='button';
          button.setAttribute('aria-label',tr(entry.label)+' — '+name);
          button.onclick=()=>entry.run?entry.run():refreshPackages(entry.action,entry.body);
          actions.appendChild(button);
        }
      }else if(destination===packageRows && entries.length===1 && entries[0].action==='import'){
        const entry=entries[0];
        const button=node('button','↓','secondary widget-package-gear');button.type='button';
        button.setAttribute('aria-label',entry.label);
        button.title=entry.label;
        button.onclick=()=>refreshPackages(entry.action,entry.body);
        actions.appendChild(button);
      }else if(entries.length){
        const menu=node('div',undefined,'widget-package-menu-items');
        menu.id=(destination===packageRows?'widget-package-menu-':'receiver-widget-menu-')+destination.children.length;
        menu.setAttribute('popover','auto');
        const gear=node('button','⚙','secondary widget-package-gear');gear.type='button';
        gear.setAttribute('aria-label','Actions for '+name);
        gear.setAttribute('popovertarget',menu.id);
        gear.title='Actions for '+name;
        gear.onclick=()=>{
          const bounds=gear.getBoundingClientRect();
          menu.style.left=Math.max(8,bounds.right-240)+'px';
          menu.style.top=Math.max(8,Math.min(bounds.bottom+6,global.innerHeight-150))+'px';
        };
        if(filename)menu.appendChild(node('bdi',filename,'widget-package-filename'));
        for(const entry of entries){
          const button=node('button',tr(entry.label),'secondary');button.type='button';
          button.onclick=()=>entry.run?entry.run():refreshPackages(entry.action,entry.body);menu.appendChild(button);
        }
        actions.appendChild(gear);actions.appendChild(menu);
      }
      destination.appendChild(row);
    }
    const receiverRows=node('tbody');
    const receiverNotice=node('p');
    const retryReceiver=node('button',tr('Retry receiver check'),'secondary');
    retryReceiver.type='button';
    retryReceiver.hidden=true;
    retryReceiver.onclick=()=>void refreshReceiver();
    let receiverBusy=false, lastUnload=null, lastPickerUnload=null, lastMapsterUnload=null;
    if(selectedTarget){
      const receiverPanel=node('div',undefined,'panel');
      const receiverBody=node('div',undefined,'panel-body');
      receiverBody.appendChild(node('h3',tr('VRX widgets')));
      receiverBody.appendChild(node('p',selectedTarget.device_name+' · Serial '+selectedTarget.serial_number,'muted'));
      receiverNotice.setAttribute('role','status');
      receiverBody.appendChild(receiverNotice);
      receiverBody.appendChild(retryReceiver);
      const receiverTable=node('table');
      receiverTable.style.tableLayout='fixed';
      receiverTable.appendChild(packageHeader('Receiver version'));
      receiverTable.appendChild(receiverRows);
      receiverBody.appendChild(receiverTable);
      receiverPanel.appendChild(receiverBody);
      root.appendChild(receiverPanel);
    }
    const desktopRows=node('tbody');
    const desktopPanel=node('div',undefined,'panel');
    const desktopBody=node('div',undefined,'panel-body');
    const desktopTable=node('table');
    desktopTable.style.tableLayout='fixed';
    desktopTable.appendChild(packageHeader('PC package version'));
    desktopTable.appendChild(desktopRows);
    desktopBody.appendChild(node('h3','PC widget tools'));
    desktopBody.appendChild(desktopTable);
    desktopPanel.appendChild(desktopBody);
    let desktopAttached=false;
    function sameReceiver(receiver){
      // A receiver's identity is device_name + serial_number (serial is per-unit and unique).
      // firmware and hardware are resolved by two paths (the cmd-60 identity the UI selects on
      // vs the Service Mode read the backend returns) that legitimately format the SAME firmware
      // differently, so an exact match on them rejected a unit's own report on a Max ("Could not
      // verify widgets on the selected receiver"). Match on identity.
      return !!receiver&&!!receiver.serial_number&&
        receiver.device_name===selectedTarget.device_name&&
        receiver.serial_number===selectedTarget.serial_number;
    }
    async function refreshReceiver(operation){
      if(!selectedTarget||closed||receiverBusy)return;
      receiverBusy=true;
      retryReceiver.hidden=true;
      receiverRows.replaceChildren();
      receiverNotice.textContent=operation?'Applying receiver widget change…':'Reading receiver widgets…';
      let actionProblem='', mapsterRebootRequired=false;
      try{
        if(operation){
          const {version,...body}=operation;
          const reply=await request('/api/widgets/manager/action','POST',body).catch(()=>null);
          if(closed)return;
          mapsterRebootRequired=operation.widget_id==='mapster'&&reply?.ok===true&&reply.reboot_required===true;
          if(reply?.ok!==true){
            if(reply?.error==='PICKER_REVIEWED_PACKAGE_REQUIRED'||reply?.error==='WIDGET_PROVIDER_ARCHIVE_UNVERIFIED')
              actionProblem='Import the current Picker ZIP into the Widgets library.';
            else if(reply?.error==='PICKER_PAYLOAD_REQUIRED'||reply?.error==='PICKER_PAYLOAD_UNVERIFIED')
              actionProblem='Import the current Picker ZIP before loading.';
            else if(reply?.error==='MAPSTER_INSTALL_PACKAGES_REQUIRED')
              actionProblem='Import the current Mapster ZIP before loading.';
            else if(reply?.error==='WIDGET_BOOT_CHANGED')
              actionProblem='The receiver restarted. Review the refreshed widget status before trying again.';
            else actionProblem='The receiver did not verify the widget change.';
          }
        }
        let report=await request('/api/widgets/manager','GET');
        for(const delay of [500,1000,2000]){
          if(closed||report?.error!=='DEVICE_BUSY')break;
          await new Promise(resolve=>global.setTimeout(resolve,delay));
          if(closed)return;
          report=await request('/api/widgets/manager','GET');
        }
        if(closed)return;
        if(report?.ok!==true){
          const messages={
            DEVICE_BUSY:'The receiver is busy. Retry when the other operation finishes.',
            RECEIVER_ENROLLMENT_REQUIRED:'Service Mode enrollment is required for this receiver.',
            RECEIVER_BINDING_CHANGED:'The receiver connection changed during the check.',
            HOST_KEY_CHANGED:'The receiver’s Service Mode host key changed.',
            NETRUNNER_INVENTORY_UNVERIFIED:'The receiver did not return a verifiable NetRunner inventory.',
            NETRUNNER_PROFILE_UNSUPPORTED:'Receiver widget inventory is unavailable for this receiver profile.',
            WIDGET_STATUS_UNAVAILABLE:'The receiver widget check lost its connection or timed out.'
          };
          const code=typeof report?.error==='string'&&/^[A-Z][A-Z0-9_]{2,63}$/.test(report.error)?report.error:null;
          throw Error(code?(messages[code]||'Receiver widget check failed ('+code+').'):'The receiver widget check did not return a status.');
        }
        if(!sameReceiver(report.receiver))throw Error('The widget check returned a different receiver identity.');
        const bootId=report.receiver_session?.boot_id;
        if(report.receiver_session?.receiver_id!==report.receiver.device_id||
           typeof bootId!=='string'||!/^[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}$/.test(bootId))
          throw Error('Could not verify the receiver boot.');
        const receiverActionTarget={expected_target:report.receiver,expected_boot_id:bootId};
        if(operation&&!actionProblem&&operation.expected_boot_id!==bootId)
          actionProblem='The receiver restarted before the widget change could be verified.';
        onReceiverReport?.(report);
        const installed=typeof report.installed_version==='string'?report.installed_version:null;
        if(operation&&!actionProblem){
          if(operation.widget_id==='picker'){
            const observed=report.picker_inventory;
            if(operation.action==='unload'){
              if(observed?.state==='Absent')lastPickerUnload=operation.version;
              else actionProblem='The receiver did not verify Picker removal.';
            }else if(operation.action==='show'||operation.action==='hide'){
              if(observed?.visible!==(operation.action==='show'))
                actionProblem='The receiver did not verify Picker visibility.';
            }else if(observed?.state==='Loaded'&&observed.version===operation.version){
              lastPickerUnload=null;
            }else actionProblem='The receiver did not verify the Picker runtime.';
          }else if(operation.widget_id==='mapster'){
            const observed=report.mapster_inventory;
            if(operation.action==='unload'){
              if(observed?.ok===true&&observed.files_present===false)lastMapsterUnload=operation.version;
              else actionProblem='The receiver did not verify Mapster removal.';
            }else if(observed?.ok===true&&observed.files_present===true&&
              observed.runtime_verified===true&&observed.installed_version===operation.version){
              lastMapsterUnload=null;
            }else actionProblem='The receiver did not verify the Mapster runtime.';
          }else if(operation.action==='unload'){
            if(!installed&&report.files_present===false)lastUnload=operation.version;
            else actionProblem='The receiver did not verify removal.';
          }else if(installed===operation.version){
            lastUnload=null;
          }else actionProblem='The receiver did not verify the requested version.';
        }
        const labels={install:'Load',update:'Update',rollback:'Roll back',unload:'Unload'};
        function lifecycleActions(widgetId){
          const lifecycle=report.lifecycle;
          if(lifecycle?.schema!=='ascent.widget.lifecycle.v1'||!sameReceiver(lifecycle.receiver)||
             lifecycle.receiver?.device_id!==report.receiver.device_id||
             lifecycle.receiver_session?.receiver_id!==report.receiver.device_id||
             lifecycle.receiver_session?.boot_id!==bootId)return [];
          const operations=report.lifecycle.widgets?.[widgetId]?.operations;
          return [['load','install'],['update','update'],['rollback','rollback'],['unload','unload']].flatMap(([name,action])=>{
            const entry=operations?.[name];
            if(entry?.available!==true||!Array.isArray(entry.offers))return [];
            return entry.offers.filter(offer=>typeof offer?.release_id==='string'&&typeof offer.receiver_payload_version==='string')
              .map(offer=>({
                label:action==='unload'?tr('Unload'):tr(labels[action])+' '+offer.receiver_payload_version,
                run:()=>refreshReceiver({widget_id:widgetId,action,confirm:true,...receiverActionTarget,
                  release_id:offer.release_id,version:offer.receiver_payload_version})
              }));
          });
        }
        function receiverReleaseStatus(widgetId, base, observedVersion){
          const lifecycle=report.lifecycle;
          if(lifecycle?.schema!=='ascent.widget.lifecycle.v1'||!sameReceiver(lifecycle.receiver)||
             lifecycle.receiver_session?.receiver_id!==report.receiver.device_id||
             lifecycle.receiver_session?.boot_id!==bootId)return base;
          const widget=lifecycle.widgets?.[widgetId], release=widget?.available_receiver_release;
          if(!release||!/^\d+\.\d+\.\d+$/.test(release.package_version)||
             !/^\d+\.\d+\.\d+$/.test(release.receiver_version))return base;
          const relation=observedVersion===release.receiver_version?' · receiver version matches':
            observedVersion&&widget?.operations?.update?.available!==true?' · receiver update unavailable':'';
          return base+' · package '+release.package_version+' includes VRX '+release.receiver_version+relation;
        }
        const archives=Array.isArray(report.release_archives)?report.release_archives:[];
        const imported=archives.find(item=>item?.state==='verified'&&typeof item.version==='string');
        const classicReceiver=report.receiver.device_name==='Ascent_VRX';
        const classicLoaded=classicReceiver&&report.classic_handoff_verified===true;
        const importedNetRunner=classicReceiver&&report.lifecycle?.widgets?.netrunner?.desktop_package_versions?.length>0;
        let netrunnerNotice=report.netrunner_status_error?'NetRunner status is unavailable for this receiver.':'';
        if(report.lifecycle?.widgets?.netrunner?.operations?.unload?.reason==='netrunner_unload_not_safe')
          netrunnerNotice='NetRunner cannot be safely unloaded by this version; saved Wi-Fi settings must be preserved.';
        if(importedNetRunner&&!classicLoaded&&Object.hasOwn(report,'classic_handoff_storage')){
          const card=report.classic_handoff_storage;
          if(card?.mounted===false)netrunnerNotice='NetRunner needs a mounted microSD card on Classic.';
          else if(card?.mounted===true&&card.writable===false)netrunnerNotice='The NetRunner microSD card is read-only.';
          else if(report.classic_handoff_assets==='absent')netrunnerNotice='The NetRunner files are missing from the microSD card. This build cannot install them on Classic.';
          else netrunnerNotice='AC+ could not verify the NetRunner files on the microSD card.';
        }
        if(installed||classicLoaded||lastUnload||imported||importedNetRunner||report.files_present)
          packageRow('NetRunner',installed??lastUnload??imported?.version??'—',
            receiverReleaseStatus('netrunner',installed||classicLoaded?'Loaded':report.files_present?'Unknown':lastUnload?'Unloaded':importedNetRunner?(report.classic_handoff_assets==='absent'?'Not installed':'Unknown'):'Imported',installed),
            lifecycleActions('netrunner'),null,receiverRows);
        const picker=report.picker_inventory;
        const pickerLifecycle=report.lifecycle?.widgets?.picker;
        const importedClassicPicker=report.receiver.device_name==='Ascent_VRX'&&
          Array.isArray(pickerLifecycle?.desktop_package_versions)&&pickerLifecycle.desktop_package_versions.length>0;
        if(picker&&['Loaded','Runtime unavailable','Unknown'].includes(picker.state)){
          const pickerActions=lifecycleActions('picker');
          if(picker.state==='Loaded'&&picker.version==='1.2.1'&&typeof picker.visible==='boolean'){
            pickerActions.unshift({
              label:picker.visible?'Hide overlay':'Show overlay',
              run:()=>refreshReceiver({widget_id:'picker',action:picker.visible?'hide':'show',confirm:true,
                ...receiverActionTarget,release_id:'picker-max-1.2.1',version:picker.version})
            });
          }
          packageRow('Picker',picker.version??'—',receiverReleaseStatus('picker',picker.state,picker.version),pickerActions,null,receiverRows);
        }else if(picker?.state==='Absent'&&(lastPickerUnload||picker.load_available===true)){
          const version=report.lifecycle?.widgets?.picker?.operations?.load?.offers?.[0]?.receiver_payload_version;
          packageRow('Picker',lastPickerUnload||version||'—',lastPickerUnload?'Unloaded':'Imported',lifecycleActions('picker'),null,receiverRows);
        }else if(importedClassicPicker){
          packageRow('Picker','—',picker?.state==='Absent'?'Not installed':'Unknown',lifecycleActions('picker'),null,receiverRows);
        }
        const mapster=report.mapster_inventory;
        if(mapster?.ok===true&&mapster.files_present===true&&
          mapster.installed_version===(report.receiver.device_name==='Ascent_VRX'?'1.2.5':'1.2.2')){
          packageRow('Mapster',mapster.installed_version,receiverReleaseStatus('mapster',mapster.runtime_verified===true?'Loaded':'Runtime unavailable',mapster.installed_version),
            lifecycleActions('mapster'),null,receiverRows);
        }else if(mapster?.ok===true&&mapster.files_present===true){
          packageRow('Mapster',mapster.installed_version??'—','Unknown',[],null,receiverRows);
        }else if(mapster?.ok===true&&mapster.files_present===false&&
          (lastMapsterUnload||mapster.unloaded_version||mapster.load_available===true)){
          const classic=report.receiver.device_name==='Ascent_VRX';
          const version=classic?'1.2.5':'1.2.2';
          packageRow('Mapster',version,lastMapsterUnload||mapster.unloaded_version?'Unloaded':'Imported',lifecycleActions('mapster'),null,receiverRows);
        }
        if(operation?.widget_id==='mapster'&&!actionProblem)void refreshPackages();
        const pickerLoadReasons={
          classic_picker_factory_setup_required:'This version of AC+ cannot install Picker on this Classic yet.',
          classic_picker_package_missing:'The imported Picker package has no Classic receiver installer.',
          classic_picker_startup_package_missing:'The imported Picker package has no Classic startup files for first-time setup.',
          classic_picker_startup_unverified:'The Classic startup files are on this PC. AC+ could not verify Picker startup on the receiver.',
          classic_picker_lifecycle_unavailable:'Picker load and unload are unavailable for this Classic VRX.'
        };
        const reason=pickerLifecycle?.operations?.load?.reason;
        const classicPickerNotice=importedClassicPicker&&Object.hasOwn(pickerLoadReasons,reason)?pickerLoadReasons[reason]:'';
        const pickerUnloadReasons={
          picker_unload_not_safe:'Picker cannot be safely unloaded by this version; its saved settings and shared telemetry must be preserved.'
        };
        const unloadReason=pickerLifecycle?.operations?.unload?.reason;
        const pickerUnloadNotice=Object.hasOwn(pickerUnloadReasons,unloadReason)?pickerUnloadReasons[unloadReason]:'';
        const statusNotice=actionProblem||(operation?'Widget status verified.':receiverRows.children.length?'':'No receiver widgets found.');
        const rebootNotice=mapsterRebootRequired&&!actionProblem?'Restart the receiver to finish applying the Mapster startup change.':'';
        receiverNotice.textContent=[statusNotice,rebootNotice,netrunnerNotice,classicPickerNotice,pickerUnloadNotice].filter(Boolean).join(' ');
      }catch(problem){
        if(!closed){
          onReceiverReport?.(null);
          retryReceiver.hidden=false;
          receiverNotice.textContent=[actionProblem,problem.message||'Receiver widget status is unavailable.'].filter(Boolean).join(' ');
        }
      }finally{receiverBusy=false;}
    }
    let packageBusy=false;
    async function refreshPackages(action, body){
      if(closed||packageBusy)return;
      packageBusy=true;rescan.disabled=true;packageStatus.textContent='Scanning for widget packages…';
      packageRows.replaceChildren();desktopRows.replaceChildren();desktopPanel.hidden=true;
      try{
        if(action){
          const result=await request('/api/widgets/packages/'+action,'POST',body);
          if(closed)return;
          if(!result?.ok)throw Error('Widget action did not complete.');
          if(action==='import')void refreshReceiver();
        }
        const result=await request('/api/widgets/packages/discover','GET');
        if(closed)return;
        if(result?.ok!==true||!Array.isArray(result.packages))throw Error('Widget packages are unavailable.');
        const declarative=Array.isArray(result.declarative)?result.declarative:[];
        const monitors=Array.isArray(result.monitors)?result.monitors:[];
        onLoadedWidgets?.({tracker:result.tracker,declarative,monitors,packages:result.packages});
        const isPreviewAction=typeof body?.sha256==='string';
        packageStatus.textContent=action==='import'?'Package is in the Widgets library.':
          action==='load'?(isPreviewAction?'Widget preview loaded.':'PC widget started.'):
          action==='unload'?(isPreviewAction?'Widget preview unloaded.':'PC widget stopped.'):
          (result.packages.length||result.tracker?.loaded||declarative.length||monitors.length)?'':'No supported widget ZIPs found.';
        const packages=new Map();
        for(const item of result.packages){
          if(!item||typeof item.name!=='string'||typeof item.id!=='string'||!Object.hasOwn(sources,item.source))continue;
          const key=JSON.stringify([item.name,item.sha256||null]);
          if(!packages.has(key)||item.source==='library')packages.set(key,item);
        }
        const activeTracker=result.tracker?.loaded===true?result.tracker:null;
        const trackerActions=activeTracker?[{label:'Stop Tracker on PC',action:'unload',body:{}}]:[];
        if(typeof activeTracker?.url==='string'&&/^http:\/\/127\.0\.0\.1:\d{1,5}\/$/.test(activeTracker.url))
          trackerActions.unshift({label:'Go to Tracker',run:()=>onOpenMonitor?.('tracker')});
        let trackerListed=false;
        const listedPreviews=new Set();
        const listedMonitors=new Set();
        function monitorActions(view){
          const name=titles[view.id]||'widget';
          const actions=[{label:'Stop '+name+' on PC',action:'unload',body:{name:view.name}}];
          if(view.id!=='netrunner'&&typeof view.url==='string'&&/^http:\/\/127\.0\.0\.1:\d{1,5}\/$/.test(view.url))
            actions.unshift({label:'Go to '+name,run:()=>onOpenMonitor?.(view.id)});
          return actions;
        }
        const newestUnified=new Map();
        const newestLibraryUnified=new Map();
        for(const item of packages.values()){
          if(item.kind!=='unified')continue;
          const current=newestUnified.get(item.id);
          if(!current||String(item.version).localeCompare(String(current.version),undefined,{numeric:true})>0)
            newestUnified.set(item.id,item);
          const local=newestLibraryUnified.get(item.id);
          if(item.source==='library'&&(!local||String(item.version).localeCompare(String(local.version),undefined,{numeric:true})>0))
            newestLibraryUnified.set(item.id,item);
        }
        for(const item of packages.values()){
          if(newestUnified.has(item.id)&&newestUnified.get(item.id)!==item)continue;
          const inLibrary=item.source==='library';
          const actions=[];
          const preview=declarative.find(view=>view?.id===item.id&&view.name===item.name&&view.sha256===item.sha256);
          const tracker=inLibrary&&item.kind==='host'&&activeTracker?.name===item.name;
          const monitor=inLibrary&&item.kind==='monitor'&&monitors.find(view=>view?.name===item.name);
          const name=preview?.display_name||(Object.hasOwn(titles,item.id)?titles[item.id]:item.id);
          const state=inLibrary?'Imported':'Available in '+sources[item.source];
          const fileActions=inLibrary?[]:[{label:'Import to Widgets',action:'import',body:{source:item.source,name:item.name}}];
          packageRow(name,item.version,state,fileActions,item.name);
          if(!inLibrary)continue;

          let desktopState='Ready';
          if(tracker){
            desktopState='Running on PC';trackerListed=true;actions.push(...trackerActions);
          }else if(item.kind==='host'&&item.id==='tracker'){
            actions.push({label:tr('Open Tracker'),run:async()=>{
              const loaded=await refreshPackages('load',{name:item.name});
              if(loaded?.tracker?.loaded===true&&loaded.tracker.name===item.name)
                onOpenMonitor?.('tracker');
            }});
          }else if(monitor){
            desktopState='Running on PC';listedMonitors.add(monitor);actions.push(...monitorActions(monitor));
          }else if(item.kind==='monitor'&&item.id!=='netrunner'){
            actions.push({label:tr('Start')+' '+name+' '+tr('on PC'),action:'load',body:{name:item.name}});
          }else if(preview){
            desktopState='Preview loaded';listedPreviews.add(preview);
            actions.push({label:tr('Unload preview'),action:'unload',body:{id:preview.id,sha256:preview.sha256}});
          }else if(item.kind==='preview'&&/^[a-f0-9]{64}$/.test(item.sha256)
            &&!declarative.some(view=>view?.id===item.id)){
            actions.push({label:'Load preview',action:'load',body:{name:item.name,sha256:item.sha256}});
          }
          if(actions.length)packageRow(name,item.version,desktopState,actions,null,desktopRows);
        }
        // A combined package in the library is not itself an active desktop
        // view. Offer preparation and a deliberate desktop-only replacement;
        // receiver Load/Unload remains in the independent receiver table.
        for(const item of newestLibraryUnified.values()){
          if(!Object.hasOwn(titles,item.id)||typeof item.desktop_name!=='string')continue;
          const desktop=result.packages.find(p=>p?.id===item.id&&p.kind==='monitor'&&
            p.source==='library'&&p.name===item.desktop_name&&p.preferred===true);
          const active=monitors.find(v=>v?.id===item.id&&typeof v.name==='string');
          const name=titles[item.id], actions=[];
          let state;
          if(!desktop){
            state='PC widget needs preparation';
            actions.push({label:tr('Prepare')+' '+name+' '+tr('on PC'),action:'import',body:{source:'library',name:item.name}});
          }else if(active?.name===desktop.name){
            state='Running on PC';listedMonitors.add(active);
            actions.push(...monitorActions(active));
          }else{
            state=active?'PC widget update available':'Ready on PC';
            if(active){listedMonitors.add(active);actions.push(...monitorActions(active));}
            actions.push({label:(active?tr('Update'):tr('Start'))+' '+name+' '+tr('on PC'),action:'load',
                          body:{name:desktop.name,source:'library'}});
          }
          packageRow(name,item.version,state,actions,null,desktopRows);
        }
        if(activeTracker&&!trackerListed)packageRow('Tracker','','Running on PC',trackerActions,null,desktopRows);
        for(const view of monitors){
          if(view&&Object.hasOwn(titles,view.id)&&!listedMonitors.has(view)&&!newestUnified.has(view.id))
            packageRow(titles[view.id],view.build,'Running on PC',monitorActions(view),null,desktopRows);
        }
        for(const view of declarative){
          if(!view||typeof view.id!=='string'||typeof view.text!=='string'||typeof view.display_name!=='string'
            ||!/^[a-f0-9]{64}$/.test(view.sha256))continue;
          if(!listedPreviews.has(view))
            packageRow(view.display_name,view.version,'Preview loaded',[
              {label:tr('Unload preview'),action:'unload',body:{id:view.id,sha256:view.sha256}}],null,desktopRows);
        }
        if(desktopRows.children.length){
          if(!desktopAttached){root.appendChild(desktopPanel);desktopAttached=true;}
          desktopPanel.hidden=false;
        }
        return result;
      }catch(problem){
        if(!closed)packageStatus.textContent=problem.message||'Widget package action was not confirmed.';
      }finally{packageBusy=false;if(!closed)draw();}
    }
    function valid(doc){
      if(!doc||doc.schema!=='ascent.widget_catalog_host.v0'||!phases.has(doc.phase)||
         !Number.isSafeInteger(doc.generation)||doc.generation<0||doc.registration_performed!==false||
         doc.activation_performed!==false||doc.installation_checked!==false)return false;
      if(doc.phase==='COMPLETE'){
        const report=doc.result;
        if(!report||report.schema!=='ascent.widget_catalog.v0'||report.read_only!==true||
           report.registration_performed!==false||report.activation_performed!==false||
           report.installation_checked!==false||!Array.isArray(report.entries)||report.entries.length>64)return false;
        if(report.status==='OK'&&report.complete!==true)return false;
        if(report.status!=='OK'&&report.entries.length)return false;
      }
      return true;
    }
    const label=(labels,key,fallback)=>typeof key==='string'&&Object.prototype.hasOwnProperty.call(labels,key)?labels[key]:fallback;
    const text=(value,limit)=>typeof value==='string'&&value.length<=limit?value:'Not reported';
    function say(value){const shown=tr(value);if(status.textContent!==shown)status.textContent=shown;}
    function draw(){
      open.disabled=pending;rescan.disabled=packageBusy||pending;
      result.textContent=actionResult;
      if(!advanced)return;
      rows.replaceChildren();time.textContent='';
      if(error){say(error);return;}
      if(!observation){say(pending?'Reading catalog status…':'Catalog has not been read.');return;}
      const phase=observation.phase;
      if(phase==='SCANNING')say('Checking widget packages…');
      else if(phase==='SCAN_DELAYED')say('Folder scan is taking longer than expected.');
      else if(phase==='FAILED')say('Catalog scan failed. Rescan to check again.');
      else if(phase==='CLOSED')say('Catalog host is closing.');
      else if(phase==='NOT_STARTED')say('Catalog scan has not started.');
      else {
        const report=observation.result;
        say(report.status==='OK'?(report.entries.length?'Widget package checks completed.':'No ZIP widget packages found.'):
          label(folderStates,report.status,'Catalog result is unavailable.'));
        if(typeof observation.observed_at==='string'&&observation.observed_at.length<=64&&/^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})$/.test(observation.observed_at)&&Number.isFinite(Date.parse(observation.observed_at)))
          time.textContent='Last scan completed at '+new Date(observation.observed_at).toISOString();
        for(const entry of report.entries){
          const row=node('tr');
          const verified=['VALIDATED_PREVIEW','DUPLICATE_COPY','VERSION_CONFLICT'].includes(entry?.status)&&entry.package?.validated===true&&
            entry.package.executable===false&&entry.package.publisher_verified===false;
          const values=[verified?text(entry.package.id,64):'Not validated',verified?text(entry.package.version,64):'Not established',
            text(entry?.source_name,255),label(packageStates,entry?.status,'Package check unavailable')];
          if(entry?.status==='VALIDATED_PREVIEW'&&!verified)values[3]='Package check unavailable';
          for(const [index,value] of values.entries()){const cell=node('td');cell.style.overflowWrap='anywhere';if(index<3)cell.className='mono';const isolated=node('bdi',value);cell.appendChild(isolated);row.appendChild(cell);}
          rows.appendChild(row);
        }
      }
    }
    function clearTimer(){if(timer!==null){cancel(timer);timer=null;}}
    function failure(code,action){
      if(code==='DESKTOP_HOST_SESSION_REQUIRED')return 'This catalog requires the desktop host session.';
      if(code==='FOLDER_OPEN_UNSUPPORTED')return 'Folder opening is available in the Windows desktop application.';
      if(code==='FOLDER_OPEN_REFUSED')return 'Folder opening was not confirmed. Check the Widgets folder before retrying.';
      if(code==='CATALOG_NOT_STARTED')return 'Catalog host is not available.';
      return action==='open'?'Folder-opening request did not finish. Check whether the folder opened before retrying.':
        action==='rescan'?'Rescan request did not finish. Catalog state is not established.':'Catalog status could not be read.';
    }
    async function read(action){
      if(closed||pending||observation?.phase==='CLOSED')return;
      clearTimer();pending=true;const serial=++epoch;error='';actionResult='';
      if(action)observation=null;
      draw();
      let actionAccepted=false;
      try{
        let reply=await request(action?paths[action]:paths.status,action?'POST':'GET');
        if(closed||serial!==epoch)return;
        if(reply?.error)throw {code:reply.error};
        if(action==='open'){
          if(reply?.ok!==true||reply.open_requested!==true)throw {code:'OPEN_NOT_CONFIRMED'};
          actionAccepted=true;actionResult='Folder opening requested.';
          if(!advanced)return;
          reply=await request(paths.status,'GET');
          if(closed||serial!==epoch)return;
          if(reply?.error)throw {code:reply.error};
        }
        if(!valid(reply))throw {code:'INVALID_CATALOG_REPLY'};
        observation=reply;
      }catch(problem){
        if(closed||serial!==epoch)return;
        observation=null;error=failure(problem?.code,actionAccepted?null:action);
        if(!advanced)actionResult=error;
      }finally{
        if(!closed&&serial===epoch){
          pending=false;draw();
          if(observation&&['SCANNING','SCAN_DELAYED'].includes(observation.phase))
            timer=schedule(()=>{timer=null;read();},750);
        }
      }
    }
    open.onclick=()=>read('open');
    rescan.onclick=()=>{if(advanced)read('rescan');return Promise.all([refreshPackages(),refreshReceiver()]);};
    draw();
    if(advanced)read();
    refreshPackages();
    refreshReceiver();
    return {close(){closed=true;epoch++;clearTimer();}};
  }
  global.AscentWidgetCatalog=Object.freeze({mount});
})(globalThis);
